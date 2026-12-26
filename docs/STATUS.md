# Estado — historia-veterinaria

perfil: app
ciclo: activo

Protocolo: `docs/status-protocol.md` del vault. Origen: triage de proyectos `F:\PROYECTOS-TRIAGE.md` (2026-11-18).

## T-001 · Commitear cambios pendientes
- status: done
- owner: claude
- verified: 2026-11-19
- evidence: 5 archivos sin commitear. 2026-11-19: commit e3fa433 pusheado (botones pill, focus visible, acento AA, DESIGN.md). 2026-11-20: desplegado en CF Pages (https://9b7b9480.historia-veterinaria.pages.dev, HEAD a670636), dominio 200 y CSS con focus ring
- verify: `git -C F:/products/geosdata/historia-veterinaria status --porcelain`
## T-002 · Definir canal de captación
- status: open
- owner: josse
- verified: 2026-11-18
- evidence: Live: historia-veterinaria.geosdata.com 200, sin canal definido
- verify: `curl -s -o /dev/null -w '%{http_code}' https://historia-veterinaria.geosdata.com`

## T-003 · Ficha de ejemplo y exportación editable
- status: done
- owner: codex
- verified: 2026-12-15
- evidence: Implementación local en Chromium a 390 y 1440 px. Dos descargas .doc por tamaño, con tildes, entrada escapada, rechazo de ficha parcial sin paciente y confirmación de reemplazo. Se conservó la plantilla vacía. Sin ejecutar Microsoft Word. 2026-12-18: fusionado a main (4e9bfe8); primer make deploy-web falló por memoria; reintento desplegado (b6616068.historia-veterinaria.pages.dev). En vivo: generador con id="example"; /app/ 200 e idéntico a web/dist/index.html, su JS 200.
- verify: `git grep -F 'id="example"' -- site/src/pages/generador-historia-clinica-veterinaria.astro`
- machine: personal
- ramas: historia-veterinaria@feat/primer-uso-20261215

## T-004 · Registro de visitas
- status: done
- owner: claude
- verified: 2026-12-19
- evidence: Middleware con filtro de bots hacia jotive_fleet_pageviews, proyecto historia-veterinaria. Cubre el sitio y /app/. Visitas de prueba recibidas en el dataset el 2026-12-19 22:02 UTC. Datos desde esa fecha.
- verify: `grep -c writeDataPoint site/functions/_middleware.ts`

## T-005 · Formulario de contacto conectado al CRM
- status: done
- owner: claude
- verified: 2026-12-26
- pedido: «procede con el formulario y registra los cuatro proyectos»
- sesion: claude 4b4a23d4
- entra: formulario en la portada, aviso de datos en `/privacidad/`, enlaces en el pie. No entra: otras páginas ni la app.
- evidence: 4ee67dd publicado el 2026-12-26 (Pages 0856f7c8); prueba ok en escritorio, móvil y sin JavaScript; solution-reviewer y ui-reviewer atendidos; envío real desde el sitio con 200, contacto en el CRM y alerta en JChannel a las 08:57:41. Astro 4 quita las barras invertidas de `pattern` al compilar: se escribe con `[.]`
- verify: `python site/tests/contact_form.py` tras `npm run build` en `site/`
