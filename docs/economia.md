---
producto: Historia Veterinaria
slug: historia-veterinaria
estado: apuesta
precio: 29000
moneda: COP
cobro: mensual
clientes_pagos: 0
mrr: 0
costo_fijo_mes_usd: 0.37
margen_cliente: 27465
equilibrio_clientes: 1
primer_salto: "7 clientes (Resend 3000/mes)"
escala:
  - { clientes: 1, ingresos: 29000, comisiones: 1137, infra: 1466, margen: 26397, horas: 0.8 }
  - { clientes: 10, ingresos: 290000, comisiones: 11368, infra: 74628, margen: 204004, horas: 7.8 }
  - { clientes: 100, ingresos: 2900000, comisiones: 113680, infra: 153336, margen: 2632984, horas: 78.3 }
  - { clientes: 1000, ingresos: 29000000, comisiones: 1136800, infra: 1597309, margen: 26265891, horas: 783.4 }
revisado: 2026-12-08
---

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

- Verificación por escala (7b): el punto de equilibrio sigue en 1 cliente pago con el fijo prorrateado (USD 0,37) y con los usuarios gratis dentro del free tier compartido; el margen total con 1 cliente es COP 26.397. El costo fijo de la sección 4 (que cargaba dominio y registro enteros) es un tope conservador, no una suma de la flota.
- Lectura: el primer salto de costo aparece con 7 clientes pagos (Resend (3.000/mes)). Con 100 clientes el soporte implica 78 horas al mes (con 567 usuarios gratis), cerca de 0,5 jornadas de 160 horas: el cuello de botella es el tiempo de Josse, no la infraestructura.

## 7b. Escala
Los free tiers son de la flota, no del producto: los límites y saltos de plan salen de
`projects/geosdata/infra/COSTOS-COMPARTIDOS.md` (consultado 2026-12-08). Este producto se calcula solo, con el resto de la flota en su nivel actual; las tablas de distintos productos no se suman.

| Clientes pagos | Usuarios gratis (por conversión) | Costo infra/mes (con saltos de plan) | Comisiones | Horas de soporte/mes | Margen total/mes |
|---|---|---|---|---|---|
| 1 | 6 | USD 0,4 (COP 1.466) | COP 1.137 | 0,8 | COP 26.397 |
| 10 | 57 | USD 18,7 (COP 74.628) | COP 11.368 | 7,8 | COP 204.004 |
| 100 | 567 | USD 38,3 (COP 153.336) | COP 113.680 | 78,3 | COP 2.632.984 |
| 1.000 | 5.667 | USD 399,3 (COP 1.597.309) | COP 1.136.800 | 783,4 | COP 26.265.891 |

- Supuestos: conversión gratis a pago 15 % (Probeta calibrado a COP 29.000); usuarios gratis = clientes × (1 − c) ÷ c. Un usuario gratis consume el 20 % de lo que consume un cliente pago (supuesto: la prueba de 14 días usa cerca del 50 % y el gratis permanente cerca del 5 %). Consumo por cliente pago: 100 pedidos al día (3.000 al mes) y 200 correos al mes; se supone proyecto Neon propio (ADR-012) porque en geosdata-platform suspendería también auth y billing. Soporte: 0,50 h por cliente pago al mes y 0,05 h por usuario gratis (supuestos); la tarifa de tiempo de Josse es 0 por decisión, se reportan solo horas. Comisión: link de pago de MercadoPago, 3,92 % efectivo, sin IVA al cliente.
- Costo infra = fijo prorrateado (dominio, Artifact Registry y Secret Manager de la flota ÷ 17 productos = USD 0,37) más consumo por encima del free tier compartido. Sustituye al costo variable de la sección 5, que valoraba cada pedido a tarifa de pago aunque cayera en el free tier.
- Saltos incluidos: (1) Neon: el proyecto propio supera 100 CU-h (unas 400 horas despierto a 0,25 CU) desde 57 clientes; en el plan Free se suspende, así que hay que pasar la organización a Launch (USD 0,106 por CU-h, sin CU-h incluidas). Se atribuye el consumo del proyecto más la parte proporcional del consumo de toda la flota que deja de ser gratis: 48 % con 100 clientes. (2) Resend: desde 7 clientes (con sus usuarios gratis) la flota pasa de 3.000 correos al mes y de 100 al día; plan Pro USD 20 por 50.000 y USD 0,90 por 1.000 adicionales. Se atribuye por participación en los correos de la flota: 99 % con 100 clientes (base de otros servicios supuesta en 400 al mes). (3) Cloud Run: desde 268 clientes se acaba el margen de vCPU-s del free tier de la flota (unos 1,7 millones de pedidos adicionales al mes); después es lineal, USD 2,93 por millón de pedidos (tarifa de memoria, no verificada).
- Regla de sanidad: el punto de equilibrio sale en 1 o 2 clientes, así que esta tabla es obligatoria antes de recomendar. Si las 4 apuestas crecen a la vez, cada salto de flota se reparte entre ellas y llega antes (los umbrales son por usuarios de toda la flota).

## 8. Apuesta o corte
- Corte (PIVOTES.md, LOCKS-20260507-01): 12 a 20 páginas SEO por especie y formato más una en inglés. Menos de 100 historias generadas o menos de 3 registros con páginas indexadas, congelar; 100 a 500 o 3 a 9, repetir; más de 500 o 10 registros, o un pago, profundizar.
- Antes de lanzar: citar la norma (verificar Comvezcol y Ley 576 de 2000), garantía de exportación, capturas reales, aclarar recordatorios.
- Costo de la apuesta: infra USD 0,70 en 14 días; LLM de ejecución USD 0; Probeta y miner aparte.
- Si no llega: congelar la apuesta SEO y dejar la app como está; reencuadrar solo si las impresiones suben y no hay registros (canibalización).
