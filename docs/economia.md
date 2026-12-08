# Economía — Historia Veterinaria (plantilla gratis a gestor)

- Estado: apuesta de 14 días
- Decisión vigente y fecha: apuesta de 14 días recomendada (MEDICION.md, 2026-12-08); pendiente de aprobación de Josse
- Última revisión: 2026-12-08 · verify: `curl -sI https://historia-veterinaria.geosdata.com` y `node tools/scripts/resource-usage.mjs` (vault Core)

## 1. Demanda (señal pública)
- Fuente: demand-miner 2026-12-08. Semillas: `formato historia clinica veterinaria` (co), `historia clinica veterinaria pdf` (co), `veterinary medical record template` (us).
- Veredicto: **débil con chispa** en español (la semilla amplia dio 13 preguntas, la de PDF solo 3); en inglés, ruido mezclado con medicina humana y escuela veterinaria.
- Señales textuales: "formato historia clínica veterinaria pdf / word / excel", "programa para historias clinicas gratis", "software para veterinaria", "veterinary medical record requirements", "veterinary medical records laws".
- Competencia y quejas: Kafovet ("deberían poner precios de la suscripción", "I can't back up, I can't export report"), Gestión Veterinaria ("muy costosa", "solo una persona puede actuar" en la versión paga). Hueco: precio claro, exportación y varios dispositivos.

## 2. Panel sintético (Probeta)
- Fecha 2026-12-08, pack `historia-veterinaria`, precios COP 29.000, 59.000 y 99.000 al mes.
- Veredicto: probaría 3, quizás luego 1, se va 2, pagaría ya 0. Claridad 3,67, confianza 2,83. Compromiso: **pagaría tras probar 4, no lo usaría 2**.
- Rango aceptable COP 25.000 a 55.000. Óptimo COP 45.000. Máxima recaudación COP 29.000. Conversión calibrada: 15 % a 29.000, 0 % a 59.000 y 99.000.
- Modo URL sobre la web viva (2026-12-08): probaría 5, se va 1; claridad 4,17, confianza 3,50 (veredicto "adoptaría a probar", sin pago medido).
- Objeciones: falta de respaldo normativo explícito (Comvezcol y Ley 576 de 2000, según el panel; sin verificar), modo sin conexión ambiguo, canibalización por la plantilla gratis, recordatorios de vacunas sin definir, sin capturas reales, sin agenda multiusuario.
- Disparadores de pago: (1) recordatorios de vacunas por WhatsApp que traigan pacientes de vuelta; (2) registro rápido en consulta a domicilio, sin señal; (3) exportar historias y emitir fórmula médica en PDF.
- Aviso: hipótesis simulada; el precio real se valida en la landing.

## 3. Precio
| Plan | Precio | Moneda | Cobro | Qué incluye |
|---|---|---|---|---|
| Plantilla y generador | 0 | COP | n/a | formato en PDF, sin registro |
| Independiente (sugerido) | 29.000 | COP/mes | link de pago MercadoPago o Nequi/Bre-B | 1 veterinario, pacientes ilimitados, exportación |
| Consultorio | 59.000 | COP/mes | ídem | hasta 3 veterinarios |
| Clínica | 99.000 | COP/mes | ídem | hasta 6 |

- 14 días gratis en los planes de pago. Precios sin IVA (supuesto, sección 6).
- USD 9 en inglés: **pendiente**, sin Merchant of Record.

## 4. Costo fijo mensual
| Servicio | Plan o tier | Uso actual frente al límite | Costo/mes | Fuente y fecha |
|---|---|---|---|---|
| Cloud Run `historia-veterinaria-api` (us-central1, `max-instances` 1) | free tier | 2,5 % de pedidos de la flota | USD 0 | DONDE-DESPLEGAR.md, 2026-11-20 |
| Neon, base `historia_veterinaria` en geosdata-platform | free, ~210 MB de 1 GB en el proyecto | compartido | USD 0 | INVENTARIO-PLATAFORMA.md, 2026-11-20 |
| Cloudflare Pages `historia-veterinaria` | free | 41 proyectos | USD 0 | INVENTARIO-PLATAFORMA.md, 2026-11-21 |
| Dominio prorrateado | ~USD 12/año | flota; se carga entero a cada producto, no es suma | USD 1,0 | UNIT-ECONOMICS.md, 2026-05-07 (supuesto) |
| Artifact Registry y Secret Manager (exceso) | ya cobran | flota | USD 0,5 (supuesto) | DONDE-DESPLEGAR.md, 2026-11-20 |
| **Total fijo** | | | **USD 1,5 (COP 6.000)** | |

- Con usuarios reales: subir `max-instances` de 1 a 3 (sin costo adicional dentro del free tier).

## 5. Costo variable por cliente activo al mes
| Concepto | Supuesto de uso | Costo unitario | Costo/cliente |
|---|---|---|---|
| LLM | no usa | 0 | USD 0 |
| Almacenamiento | historias en filas de Neon; PDFs generados en el cliente | ~USD 0 | USD 0,01 |
| Correo (recordatorios de vacunas) | 200 correos al mes por consultorio | free hasta 3.000; luego USD 20 por 50.000 (Resend, 2026-12-08) | USD 0,08 |
| WhatsApp y SMS | enlace `wa.me` sin API | 0 | USD 0 |
| **Total** | | | **USD 0,10 (COP 400)** |

## 6. Cobro e impuestos
- Sin empresa registrada: Josse cobra como persona natural. No se escribe NIT ni razón social.
- Link de pago de MercadoPago a la cuenta personal: 3,29 % + IVA sobre la comisión (3,92 % efectivo), "al instante". Fuente: mercadopago.com.co/herramientas-para-vender/link-de-pago, consultada 2026-12-08, página sin fecha.
- Transferencia Nequi o Bre-B: sin comisión, verificación manual.
- Suscripción automática y cobro en USD: **pendiente**, sin empresa ni Merchant of Record.
- Impuestos: **supuesto** persona natural no responsable de IVA bajo el tope del art. 437 par. 3 del Estatuto Tributario (3.500 UVT; UVT 2026 = COP 52.374, unos COP 183 millones al año; por confirmar con un contador). Precios sin IVA; margen sin IVA. Renta, retenciones e ICA no modeladas.

## 7. Margen y punto de equilibrio
- Ingreso neto a COP 29.000: comisión COP 1.135, neto COP 27.865.
- Margen por cliente (menos COP 400): **COP 27.465 (95 %)**.
- **Punto de equilibrio = COP 6.000 ÷ 27.465 = 1 cliente pago** (0,22 redondeado hacia arriba).
- Clientes y MRR actuales: sin dato verificado en las fuentes leídas; supuesto 0 pagos.

## 8. Apuesta o corte
- Corte (PIVOTES.md, LOCKS-20260507-01): 12 a 20 páginas SEO por especie y formato más una en inglés. Menos de 100 historias generadas o menos de 3 registros con páginas indexadas, congelar; 100 a 500 o 3 a 9, repetir; más de 500 o 10 registros, o un pago, profundizar.
- Antes de lanzar: citar la norma (verificar Comvezcol y Ley 576 de 2000), garantía de exportación, capturas reales, aclarar recordatorios.
- Costo de la apuesta: infra USD 0,70 en 14 días; LLM de ejecución USD 0; Probeta y miner aparte.
- Si no llega: congelar la apuesta SEO y dejar la app como está; reencuadrar solo si las impresiones suben y no hay registros (canibalización).
