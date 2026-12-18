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
- evidence: Implementación local en Chromium a 390 y 1440 px. Dos descargas .doc por tamaño, con tildes, entrada escapada, rechazo de ficha parcial sin paciente y confirmación de reemplazo. Se conservó la plantilla vacía. Sin ejecutar Microsoft Word. 2026-12-18: fusionado a main (4e9bfe8); make deploy-web falló por memoria agotada en JOSSEPC (VirtualAlloc failed), producción sigue con la versión anterior.
- plan: correr `make deploy-web` con RAM libre y comprobar que el generador en vivo contiene id="example" y que /app/ sigue sirviendo el acceso
- verify: `git grep -F 'id="example"' -- site/src/pages/generador-historia-clinica-veterinaria.astro`
- machine: personal
- ramas: historia-veterinaria@feat/primer-uso-20261215
