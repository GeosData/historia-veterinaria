import functools
import json
import pathlib
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import expect, sync_playwright

DIST = pathlib.Path(__file__).resolve().parent.parent / "dist"
SHOTS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
CAPTURE = "https://crm.geosdata.com/api/leads/capture"
CORS = {"access-control-allow-origin": "*", "access-control-allow-headers": "content-type, x-product-key"}
EMAIL = "sonia.salas@clinicas.example.com"
MESSAGE = "Necesito el carnet con mi logo"
FAILURES = ((429, "en una hora"), (400, "Revisa el correo"), (500, "No se pudo enviar"), (None, "No sabemos si llegó"))


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def shoot(target, name, **options):
    if SHOTS:
        target.screenshot(path=SHOTS / f"{name}.png", **options)


def check_form(browser, base, name, width, height):
    context = browser.new_context(viewport={"width": width, "height": height})
    page = context.new_page()
    page.set_default_timeout(30000)
    errors, sent, reply = [], [], {"status": 200}
    page.on("pageerror", lambda e: errors.append(str(e)))

    def crm(route):
        if route.request.method == "OPTIONS":
            return route.fulfill(status=204, headers=CORS)
        sent.append(route.request)
        if reply["status"] is None:
            return route.abort()
        return route.fulfill(status=reply["status"], headers=CORS, json={"ok": reply["status"] == 200})

    context.route("**/*", lambda r: r.continue_() if r.request.url.startswith(base) else r.abort())
    context.route(CAPTURE, crm)
    page.goto(f"{base}/", wait_until="load")
    section = page.locator("#contacto")
    send = page.get_by_role("button", name="Enviar mensaje")
    email, message = page.get_by_label("Tu correo"), page.get_by_label("¿Qué necesitas?")
    error = page.locator("#contact-error")

    send.click()
    email.fill(EMAIL)
    message.fill("   ")
    send.click()
    message.fill(MESSAGE)
    email.fill("ana@clinica")
    send.click()
    assert not sent, "sent incomplete data"

    email.fill(EMAIL)
    for status, text in FAILURES:
        reply["status"] = status
        send.click()
        expect(error).to_contain_text(text)
        expect(error).to_be_visible()
        expect(message).to_have_value(MESSAGE)
        expect(error).to_be_in_viewport()
        expect(email if status == 400 else send).to_be_focused()
        expect(error.get_by_role("link")).to_have_count(0 if status == 400 else 1)
    shoot(section, f"{name}-error")

    reply["status"] = 200
    page.get_by_label("Tu nombre").fill("Ana")
    send.dblclick()
    expect(page.get_by_role("heading", name="Recibimos tu mensaje")).to_be_visible()
    expect(page.locator("#contact-done")).to_be_focused()
    expect(page.locator("#contact-email")).to_have_text(EMAIL)
    expect(error).to_be_hidden()
    assert len(sent) == len(FAILURES) + 1, "a double click sent twice"
    assert json.loads(sent[-1].post_data) == {
        "name": "Ana", "email": EMAIL, "message": MESSAGE, "source": "sitio: inicio"}
    assert len(sent[-1].headers["x-product-key"]) == 32 and "?" not in sent[-1].url
    shoot(section, f"{name}-sent")

    page.get_by_role("button", name="Enviar otro mensaje").click()
    expect(message).to_be_focused()
    expect(message).to_have_value("")
    shoot(section, f"{name}-empty")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "the page overflows"

    page.get_by_role("link", name="Cómo los tratamos").click()
    expect(page.get_by_role("heading", level=1, name="Cómo tratamos tus datos")).to_be_visible()
    shoot(page, f"{name}-privacy", full_page=True)
    assert not errors, errors
    context.close()
    print("ok", name, flush=True)


def check_without_javascript(browser, base):
    context = browser.new_context(java_script_enabled=False)
    page = context.new_page()
    page.goto(f"{base}/", wait_until="domcontentloaded")
    expect(page.locator("#contact-send")).to_be_disabled()
    expect(page.locator("#contacto noscript a")).to_be_visible()
    context.close()
    print("ok without javascript", flush=True)


server = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(DIST)))
threading.Thread(target=server.serve_forever, daemon=True).start()
base_url = f"http://127.0.0.1:{server.server_port}"
if SHOTS:
    SHOTS.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    chromium = p.chromium.launch()
    check_form(chromium, base_url, "desktop", 1280, 900)
    check_form(chromium, base_url, "mobile", 375, 800)
    check_without_javascript(chromium, base_url)
    chromium.close()
