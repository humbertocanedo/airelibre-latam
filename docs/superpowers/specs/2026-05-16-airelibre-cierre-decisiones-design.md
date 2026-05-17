# AireLibre LATAM — Cierre de decisiones pre-clock y ajustes al PLAN_48H

**Fecha:** 2026-05-16
**Autor:** Humberto + Claude (sesión de brainstorming)
**Propósito:** Snapshot de decisiones cerradas antes del arranque del reloj del hackathon de 48h, más ajustes al `docs/PLAN_48H.md` original derivados del formato real de entregables (video grabado en lugar de pitch en vivo). Este documento es de referencia: lo que ya está aquí no se vuelve a discutir durante la ejecución.

---

## Contexto

Hackathon de 48 horas calendario, track Environment & Climate Risk en LATAM, dos personas en turnos secuenciales sobre la misma máquina y misma cuenta de Claude Max. Proyecto: AireLibre LATAM, monitor independiente de polución industrial sobre comunidades vulnerables, con Topolobampo (Sinaloa) como caso ancla.

El plan operativo de 48h ya existe en `docs/PLAN_48H.md`. Este spec NO lo reemplaza — lo corrige donde la realidad cambió respecto al plan original y consolida decisiones que estaban abiertas en la sección Modo A de `CLAUDE.md`.

## Decisiones cerradas

### Equipo y turnos

- 2 personas en turnos secuenciales. Una codea a la vez. Sin paralelo.
- Canal de comunicación entre turnos: **Telegram**.
- Voz en off del video: **Humberto**. Editora del video: **compañera**.
- Idioma del video: **español** (sin subtítulos en otro idioma a menos que la rúbrica los pida).
- `HANDOFF.md` se actualiza siempre antes de soltar el teclado. Sin excepciones.
- Commits cada hora, push cada 2h, sin `--no-verify`.
- Lectura de `PROTOCOLO_TURNOS.md` confirmada por ambos. Acceso al repo y a la sesión de Claude Max confirmado por ambos.

### Reparto de turnos confirmado

| Tramo | Persona activa | Bloques cubiertos |
|---|---|---|
| H0-H21 | Humberto | B0 (setup), B1 (pipeline datos), B2 (backend + Claude), parte de B3 (frontend mock) |
| H21-H42 | Compañera | resto de B3, B4 (conexión real + Tula), B5 (pulido + Telegram + guión video), B6 (deploy + deck + borrador documento) |
| H42-H48 | Humberto | B7 (grabación voz + edición final + cierre documento), B8 (render + entrega del paquete) |
| H28 | Llamada obligatoria de medio camino | cierre del Bloque 4, alineación final tramo |

**Coordinación crítica:** la editora del video está off-duty durante H42-H48 (cuando se graba la voz y se renderiza). Para que no la editora "haga su parte" pero sin estar activa:
- Durante H36-H42 (su turno, Bloque 6) hace el **rough cut** del footage del demo (cortes secos, sin voz). Lo deja en una carpeta clara.
- Humberto en H42-H48 (su turno, Bloque 7-8) graba la voz, la sincroniza al rough cut y hace render final.
- Cualquier ajuste de edición durante H42-H48 lo hace Humberto solo. La editora no entra de vuelta.

### Producto y alcance

| Dimensión | Decisión |
|---|---|
| Stack | Next.js 15 + MapLibre + deck.gl + FastAPI + Supabase (PostGIS) + Earth Engine + Claude Sonnet 4.6 |
| Modelo Claude | `claude-sonnet-4-6` para todo, con prompt caching del system prompt |
| Caso ancla | Topolobampo, Sinaloa (Pacífico Mexinol + GPO Amoniaco, sitio Ramsar 2025) |
| Zonas piloto | Topolobampo principal + Tula como zona 2 (cortable) |
| UI base | v0.dev con `prompts/v0_dashboard.md`, integración con Claude Code |
| Mobile responsive | Nice-to-have (15% deseable), cortable si va atrasado |
| Nombre del producto | AireLibre LATAM |
| Repo | Público en GitHub desde minuto 0 |
| Licencia | MIT |

### Entregables del hackathon (todos formales)

1. **Video de 3 minutos** grabado, con voz en off y screen recording del demo. Este es el cambio crítico vs el plan original, que asumía pitch en vivo.
2. **Deck/slides en PDF** (8 slides, base en `docs/PITCH.md`).
3. **Documento escrito** (1 página máxima, formato libre — insurance por si la plataforma de entrega lo pide; rúbrica no lo exige).
4. **URL pública del demo** desplegado y funcionando.
5. **Repo GitHub público** con README claro.

### Plan B Earth Engine

Si EE no aprueba en H3-H4 del Bloque 1:

- 100 hexágonos sintéticos sobre Topolobampo.
- NO₂ entre 8-65 µmol/m² con distribución espacial que tenga sentido (más alto cerca de la bahía).
- **Marcados explícitamente como "datos de demo"** en el reporte de Claude y en el footer del mapa. La integridad sobre todo.

## Pre-clock playbook (próximas 2-6h hasta H0)

Estado al momento del spec: Google Cloud Project creado + Earth Engine solicitado. Falta el resto.

| Min | Acción | Estado |
|---|---|---|
| 0-15 | Crear Google Cloud Project + solicitar Earth Engine | ✅ hecho |
| 15-45 | Llamada con compañera (agenda fija — ver sección siguiente) | en curso / pendiente |
| 45-105 | Setup técnico: Supabase + schema, repo público con MIT, `.env`, Anthropic key, Vercel, Telegram bot, Claude Code + Context7 MCP | pendiente |
| 105-120 | Smoke test: backend levanta, frontend levanta, Claude Code responde | pendiente |
| 120+ | Comer, dormir si alcanza, llegar al H0 fresco | pendiente |

Bandera roja activa: si Google Cloud pide verificación de tarjeta y tarda, no esperes — sigue con el setup mientras EE entra en cola.

## Llamada con compañera

Llamada realizada antes del H0. Salidas:

- Canal: Telegram.
- Voz en off: Humberto. Editora: compañera.
- Idioma del video: español.
- Reparto de turnos: ver sección "Reparto de turnos confirmado" arriba.
- Llamada obligatoria de medio camino acordada a las **H28** (cierre del Bloque 4).
- Lectura de `PROTOCOLO_TURNOS.md` confirmada por ambos.
- Acceso al repo y a Claude Max confirmado por ambos.

## Ajustes al PLAN_48H.md original (Bloques 5-8)

El plan original asume pitch en vivo. Con video grabado como entregable principal, estos cuatro bloques se reescriben así. **Los bloques 0-4 quedan intactos.**

### Bloque 5 (H28-H36) — Pulido + Telegram + guión final del video

- Pulido visual del demo (sin cambio).
- Bot Telegram (sin cambio, cortable).
- Guión escrito completo del video de 3 min. Base: `docs/PITCH.md` adaptado a primera persona narrativa para voz en off.
- Sale del bloque: el "video respaldo 90 seg" del plan original. Ya no es respaldo; se hace después con narrativa completa.

### Bloque 6 (H36-H42) — Deploy + deck + borrador documento escrito

- Deploy frontend Vercel + backend Railway (sin cambio).
- Mobile responsive (sin cambio, cortable).
- Deck PDF 8 slides (sin cambio, ahora entregable formal).
- Borrador del documento escrito (1 página máxima — insurance, rúbrica no lo exige). Estructura sugerida: problema → solución → caso ancla → métricas. ~30 min.

### Bloque 7 (H42-H46) — Grabación + edición video + cierre documento

- Reemplaza "ensayo de pitch en vivo" del plan original.
- Grabación del video con Monologue Pro o equivalente. Tomas separadas: intro, problema, demo de pantalla, cierre. Edición básica con cortes secos.
- Voz en off: Humberto (decidido en llamada previa).
- Cierre del documento escrito + verificación de cifras + revisión cruzada entre las dos.

### Bloque 8 (H46-H48) — Render final + entrega del paquete

- Reemplaza "buffer + pitch en vivo" del plan original.
- Render final del video (export 1080p).
- Verificación del paquete completo: video + deck PDF + documento escrito + URL pública + repo público accesible.
- Subida del paquete a la plataforma del hackathon.
- Verificación de que la URL pública carga desde un dispositivo externo (no la máquina de desarrollo).
- Si sobra tiempo: respaldo del video en Google Drive público.

### Plan B priorizado bloques 5-8

| Si te atrasas en bloque... | Cortas... |
|---|---|
| 5 | Bot Telegram + animaciones; el guión del video es sagrado |
| 6 | Mobile responsive + documento se reduce a 1 página; el deck es sagrado |
| 7 | Edición elaborada → tomas secas con cortes; la voz en off limpia es sagrada |
| 8 | Cero margen — el render y la entrega no se cortan |

## Lo que NO se corta nunca (actualizado al formato de entrega)

- Mapa con hexágonos reales de Sentinel-5P sobre Topolobampo (o sintéticos marcados como demo).
- Al menos 1 reporte generado por Claude API en vivo dentro del demo grabado.
- Caso Topolobampo en video con las 7 cifras verificadas de `docs/CASO_TOPOLOBAMPO.md`.
- URL pública del demo accesible.
- **Video de 3 min entregado** (sustituye "pitch de 3 min cronometrado" del plan original).
- Deck PDF + documento escrito en el paquete final.

## Lo que se corta en orden si va atrasado

1. Tula como zona 2 (queda solo Topolobampo).
2. Bot de Telegram.
3. Deploy backend a Railway (queda con ngrok).
4. Mobile responsive completo.
5. Animaciones secundarias.
6. Documento escrito a 1 página en lugar de 2.

## Confirmaciones desde la rúbrica oficial

Rúbrica procesada el 2026-05-16. Detalle en `docs/superpowers/notes/2026-05-16-rubrica-confirmaciones.md`. Resumen:

- **5 criterios con pesos:** Impacto social 30%, Moonshot 20%, Complejidad técnica 20%, Factor de novedad 15%, Listo para usar 15%.
- **Documento escrito:** la rúbrica NO lo exige. **Decisión:** reducir a 1 página máxima como insurance si la plataforma lo pide. Ahorra ~1h del Bloque 6.
- **Plataforma de entrega + deadline exacto:** la rúbrica no menciona la plataforma. **PENDIENTE ABIERTO:** ubicar el link/formulario antes de H46. Si para H40 no está, escalar a la organización del hackathon.
- **"Listo para usar" (15%) implica que los jueces probablemente prueben la URL en vivo desde su dispositivo.** Eleva:
  - URL pública estable a inversión adicional (probar desde dispositivo externo es obligatorio en Bloque 8).
  - Demo intuitivo sin instrucciones a prioridad del pulido en Bloque 5.
  - Probabilidad de que mobile responsive sí pese (jueces pueden probar en celular). Mantener nice-to-have pero defenderlo si sobra tiempo.
- **"Moonshot" (20%):** el guión del video debe enfatizar el salto cuantitativo del antes/después. Anotado para Bloque 5.
- **"Complejidad técnica" (20%) — "¿Es más que solo prompting?":** defender el pipeline Sentinel-5P + H3 + PostGIS + índice de riesgo, no solo las llamadas a Claude. Si Plan B EE se activa, marcar datos sintéticos como demo y argumentar la complejidad con el resto del pipeline.

## Pendientes que se cierran durante la ejecución

- **Plataforma de entrega + deadline exacto:** ver arriba. Ubicar antes de H46.

## Mantra operativo

> "Acabamos a tiempo y orgullosos, juntos, con menos features pero mejor demo, antes que con más features pero mal demo."

Cualquier decisión durante la ejecución que vaya contra esta frase, no se hace.
