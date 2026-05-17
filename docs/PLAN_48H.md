# Plan 48 horas — AireLibre LATAM (dos personas, turnos)

> Calibrado a ~27 horas-persona efectivas distribuidas en 48h calendario.
> Ambos programan bien. Una persona codea a la vez (misma máquina, mismo Claude).
> Relevo cada vez que el activo no puede continuar.

---

## Premisas operativas

1. **Una persona activa, otra descansa o vive su vida.** No coordinen en tiempo real durante turnos largos.
2. **Handoff escrito siempre.** Actualizar `HANDOFF.md` antes de soltar el teclado.
3. **Commits frecuentes.** Mínimo cada hora, push siempre al salir de turno.
4. **Quien entra al turno lee `HANDOFF.md` antes de tocar nada.** 5 minutos de lectura ahorran 1 hora de fricción.
5. **Protocolo de turnos vive en `PROTOCOLO_TURNOS.md`.** Léanlo los dos antes de empezar.

---

## Alcance recuperado vs plan de 24h solo

Como tienen ~27h-persona en lugar de 20h, recuperamos:

✅ **2 zonas** (Topolobampo principal + Tula secundaria)
✅ **Bot de Telegram básico** (`/start`, `/alertas`)
✅ **Deploy completo** (frontend Vercel + backend Railway)
✅ **Mobile responsive básico**
✅ **3-5 reportes hermosos pre-cacheados** (en lugar de 1-2)

Lo que sigue cortado (no se discute):

❌ 3 zonas
❌ Scraper MIA-R automático (JSON hardcoded)
❌ OpenAQ (solo Sentinel-5P)
❌ Autenticación de usuarios
❌ Suscripciones avanzadas en Telegram

---

## Mapa de bloques (horas calendario, no horas-persona)

| Bloque | H calendario | Foco | Persona sugerida |
|--------|--------------|------|------------------|
| 0 | H0-H2 | Setup + Earth Engine | Quien arranca primero (tú) |
| 1 | H2-H8 | Pipeline de datos Topolobampo | Mismo que B0, o relevo si necesita |
| 2 | H8-H14 | Backend FastAPI + integración Claude | Relevo activo, libre del cansancio del B1 |
| 3 | H14-H20 | Frontend con datos mock | Quien tenga energía visual |
| 4 | H20-H28 | Conexión real + Tula como zona 2 | Cualquiera, se complementan |
| 5 | H28-H36 | Pulido + Telegram + video | Reparto natural según fuerza |
| 6 | H36-H42 | Deploy + mobile responsive + deck | Reparto natural |
| 7 | H42-H46 | Ensayo de pitch + correcciones finales | Tú principalmente (es tu voz) |
| 8 | H46-H48 | Buffer + pitch | Tú (presentador) |

Los horas calendario son ANCHO de ventana. Si terminan un bloque antes, pasan al siguiente. Si se atrasan, aplican plan B del bloque.

---

## Bloque 0 — Setup (H0-H2)

**Quién:** Tú (eres quien tiene el plan en la cabeza).
**Duración:** 1-2 horas. Si tarda más, algo está mal.
**Entregable:** Earth Engine pidiendo aprobación, Supabase listo, repo creado, Claude Code corriendo, `.env` poblado.

Sigue `docs/PRIMEROS_60_MIN.md` paso a paso. Cuando termines, actualiza `HANDOFF.md` con:
- "Setup terminado, todo listo para Bloque 1"
- Si Earth Engine aprobó o sigue pendiente
- Cualquier credencial que falte

---

## Bloque 1 — Pipeline de datos (H2-H8)

**Quién:** Quien arrancó (tú), a menos que ya estés cansado.
**Foco:** Datos de Sentinel-5P sobre Topolobampo cargados en Supabase.
**Tiempo-persona estimado:** 4-6 horas.

### Tareas en orden

1. **H2-H3:** Notebook Colab/Jupyter para validar que Earth Engine funciona. Query simple: NO₂ promedio sobre Topolobampo último mes. Confirmar valor razonable (10-60 µmol/m²).

2. **H3-H5:** Grilla H3 nivel 7 sobre el polígono de Topolobampo. Debería dar ~80-150 hexágonos. Cargarlos a tabla `hexagonos`.

3. **H5-H7:** Pipeline que para cada hexágono extrae NO₂ y CH₄ últimos 24 meses. Carga a tabla `mediciones`. Usar batching para no agotar quota.

4. **H7-H8:** Validación. Spot check de 5 hexágonos. ¿Los valores tienen sentido? ¿La distribución es razonable?

### Prompt para Claude Code (al inicio del bloque)

```
Lee data-pipeline/ee_client.py, backend/sql/schema.sql, docs/INDICE_RIESGO.md.

Tarea: pipeline de Sentinel-5P sobre Topolobampo, cargado a Supabase.

Paso 1: notebook notebooks/01_validar_ee.ipynb que confirme que Earth Engine
funciona. Query simple de NO2 último mes sobre Topolobampo. Muéstrame el output.

Verifica con Context7 las APIs actuales de earthengine-api y h3-py. Plan primero,
después código.
```

Después de validar paso 1, sigues con paso 2, etc. **No le pidas todo de golpe.**

### Plan B si Earth Engine no aprobó

Cambia a datos sintéticos realistas:
- 100 hexágonos sobre Topolobampo
- NO₂ entre 8-65 µmol/m² con distribución que tenga sentido (más alto cerca de la bahía)
- Documentar como "datos de demo" en el reporte de Claude

**Nota crítica:** datos sintéticos son OK para demo si los marcas. Lo que NO es OK es pretender que son reales.

### Handoff al final

Actualizar `HANDOFF.md` con:
- Estado de Earth Engine (Plan A o Plan B activo)
- Cuántos hexágonos hay en BD
- Cuántas mediciones hay
- Si hay algún error visible
- Próximo paso concreto

---

## Bloque 2 — Backend + Claude (H8-H14)

**Quién:** Idealmente la persona que NO hizo bloque 1 (ojos frescos para revisar código del bloque anterior).
**Foco:** API FastAPI funcionando + reportes de Claude generados.
**Tiempo-persona estimado:** 4-5 horas.

### Tareas en orden

1. **H8-H9:** Setup local del backend. `pip install -r backend/requirements.txt`, configurar `.env`, verificar que `uvicorn main:app --reload` levanta sin errores. `curl http://localhost:8000/health` debería responder.

2. **H9-H10:** Endpoint `/zonas` y `/zonas/topolobampo/hexagonos`. Probar con curl. Validar que devuelven GeoJSON válido.

3. **H10-H12:** Integración con `services/claude.py`. Implementar `POST /hexagonos/{h3}/reporte`. Generar primer reporte real. **Es la primera magia del proyecto.**

4. **H12-H13:** Iterar el system prompt (`prompts/claude_reporte.md`). Generar 5 reportes con datos distintos. Ajustar tono. Esto es producto puro — humano decide, no Claude Code.

5. **H13-H14:** Implementar prompt caching del system prompt. Verificar costos en el dashboard de Anthropic.

### Prompt para Claude Code

```
Lee backend/main.py, backend/services/riesgo.py, backend/services/claude.py,
prompts/claude_reporte.md.

Tarea: backend FastAPI local funcionando con endpoint que genera reportes
de Claude.

Paso 1: setup backend local. Verificar que main.py corre con uvicorn sin errores.
Conectar asyncpg a Supabase desde DATABASE_URL. Endpoint /health debe responder.

Plan primero. Verifica con Context7 las APIs de FastAPI 0.115+ y anthropic SDK 0.42+.
Muéstrame el output de curl localhost:8000/health.
```

Avanza paso a paso. **No avances al siguiente endpoint hasta que el actual funcione.**

### Handoff

Backend corriendo local en puerto 8000. Lista de endpoints que funcionan. Reportes generados (cuántos, en qué se ven bien o mal). Próximo paso: frontend.

---

## Bloque 3 — Frontend mock (H14-H20)

**Quién:** Quien tenga mejor ojo visual. Aquí v0.dev hace mucho trabajo, pero hay que pulir.
**Foco:** Dashboard Next.js con mapa, panel lateral, todo con datos mock.
**Tiempo-persona estimado:** 4-6 horas.

### Tareas en orden

1. **H14-H15:** Generar UI base con v0.dev. Usar prompt de `prompts/v0_dashboard.md`. Iterar 2-3 veces hasta que se vea editorial, no SaaS-genérico.

2. **H15-H17:** Setup Next.js 15 en `/frontend`. Importar componentes de v0. Integrar `Map.tsx` que ya tenemos (MapLibre + MapboxOverlay).

3. **H17-H19:** Datos mock realistas. 100 hexágonos sobre Topolobampo, distribuidos. Un hexágono "estrella" en lat 25.59, lon -109.04 con índice 78 (crítico). Click muestra panel detallado.

4. **H19-H20:** Reporte mock con typewriter effect. Cuando clickeas "Generar reporte", aparece como si Claude lo escribiera en vivo (~30 seg de animación).

### Prompt para Claude Code

```
Lee frontend/package.json, frontend/components/Map.tsx, frontend/lib/api.ts,
frontend/lib/store.ts, prompts/v0_dashboard.md.

Tarea: dashboard Next.js 15 funcional con mapa MapLibre + deck.gl + datos mock
para Topolobampo.

Paso 1: yo voy a generar UI base con v0.dev. Tú me ayudas a integrarla en
Next.js 15 app router. Para empezar:
- Crear proyecto Next 15 con TypeScript, Tailwind, app router
- Instalar deps del package.json
- Inicializar shadcn/ui con componentes Card, Badge, Button, Progress, Tabs,
  ScrollArea, Skeleton

Plan primero. Verifica con Context7 las APIs de Next 15, deck.gl 9.1, shadcn 2.x.
```

### Handoff

Frontend corriendo en localhost:3000. Mapa visible. Click en hexágonos funciona con mocks. Lista de qué se ve bien y qué no.

---

## Bloque 4 — Conexión + Tula (H20-H28)

**Quién:** Probablemente turno largo, posiblemente relevo en medio.
**Foco:** Frontend conectado a backend real + agregar Tula como segunda zona.
**Tiempo-persona estimado:** 5-7 horas.

### Tareas en orden

1. **H20-H22:** Reemplazar mocks en `frontend/lib/api.ts` por fetches reales. Configurar CORS en backend. Verificar que mapa carga hexágonos reales con sus índices. Click en hexágono dispara fetch real.

2. **H22-H24:** Conectar generación de reportes. Reemplazar typewriter mock por llamada real a `POST /hexagonos/{h3}/reporte`. Loading state con mensajes progresivos.

3. **H24-H26:** Pre-cachear 3-5 reportes hermosos para hexágonos clave de Topolobampo. Esto es seguro de demo: si Claude API falla en vivo, los reportes ya existen en BD.

4. **H26-H28:** Tula como zona 2. Repetir pipeline de datos para Tula (puede ser más rápido porque ya está el código). Cargar a Supabase. Verificar que el selector de zona en el frontend cambia entre Topolobampo y Tula.

### Plan B si va atrasado

Si en H24 no han conectado el reporte real, **cortan Tula**. Mejor un proyecto pulido sobre Topolobampo que dos zonas medio funcionales.

---

## Bloque 5 — Pulido + Telegram + video (H28-H36)

**Quién:** Reparto natural. Persona A pule visualmente, persona B implementa Telegram.
**Foco:** Demo se ve impresionante + bot básico + video grabado.
**Tiempo-persona estimado:** 4-6 horas.

### Tareas paralelas (alternando turnos)

**Pulido visual (~3h):**
1. Recorrido demo end-to-end. Anotar TODO lo feo.
2. Top 5 fixes prioritarios. Hacerlos uno por uno.
3. Loading skeletons. Empty states. Hover states.
4. Animaciones sutiles donde tenga sentido.

**Bot de Telegram (~2h):**
1. Setup con `python-telegram-bot`. Comandos `/start`, `/zonas`, `/alertas`.
2. Endpoint en backend que publica al canal cuando hay reporte nuevo.
3. Mensaje formateado con cifras + link al reporte público.
4. Pre-publicar 2-3 alertas hermosas en el canal para demo.

**Video respaldo (~1h):**
1. Grabar demo completa 90 segundos.
2. Estructura: mapa → zoom Topolobampo → click hexágono → generar reporte → cierre.
3. Sin voz, solo screen recording. La voz va en el pitch en vivo.

### Handoff

Tres entregables independientes. Marcar cuál está terminado y cuál sigue.

---

## Bloque 6 — Deploy + mobile + deck (H36-H42)

**Quién:** Reparto según fuerza. Una persona deploy, otra deck.
**Foco:** Todo en producción + deck del pitch.
**Tiempo-persona estimado:** 4-5 horas.

### Tareas paralelas

**Deploy (~2-3h):**
1. Frontend a Vercel (5 min si lo hicieron bien en setup).
2. Backend a Railway o Render. Variables de entorno. Verificar que endpoints responden.
3. Actualizar `NEXT_PUBLIC_API_URL` en Vercel al dominio de Railway. Re-deploy frontend.
4. Probar URL pública desde teléfono.

**Mobile responsive (~1-2h):**
1. Abrir demo en teléfono. Anotar qué se rompe.
2. Fix: panel lateral se vuelve bottom drawer en mobile.
3. Fix: zoom inicial del mapa en mobile (más cerca de Topolobampo).
4. Fix: tamaños de fuente y botones touch-friendly.

**Deck del pitch (~2h):**
1. Generar HTML standalone con tailwind. 8 slides. Ver `docs/PITCH.md`.
2. Capturas reales del demo en producción.
3. Cifras grandes y memorables (las 7 que ya tienes).
4. Exportar como PDF de respaldo.

### Handoff final del bloque

Todo en producción. URL pública lista. Deck en PDF y HTML. Mobile probado.

---

## Bloque 7 — Ensayo (H42-H46)

**Quién:** Principalmente tú (es tu voz en el pitch).
**Foco:** Pitch fluido, sin sustos.
**Tiempo-persona estimado:** 2-3 horas.

### Ensayos cronometrados

1. **Ensayo 1:** Lectura completa. Probablemente 3:30. Recortar.
2. **Ensayo 2:** Con compañera haciendo de juez. Que te dispare 3 preguntas hostiles.
3. **Ensayo 3:** Con video de respaldo abierto en pestaña separada. Simular fallo de internet.
4. **Ensayo 4 (opcional):** Grabarte y revisar postura, pausas, contacto visual.

Memorizar las 7 cifras clave de `docs/PITCH.md`.

### Correcciones finales (~1h)

Solo bugs visibles en el camino exacto del pitch. **No agregar features.**

---

## Bloque 8 — Buffer + pitch (H46-H48)

**Quién:** Tú.
**Foco:** Cero código. Solo descanso, hidratación, pitch.

- Verificar que producción carga (sin tocar nada).
- Video de respaldo en pestaña abierta y muteado.
- Cifras anotadas en papel a un lado.
- Comer algo ligero. Tomar agua. Respirar.

**Pitch.**

---

## Reglas de relevo

1. **Quien sale escribe handoff.** No salir sin actualizar `HANDOFF.md`.
2. **Quien entra lee handoff.** Antes de tocar código.
3. **Commit antes de soltar teclado.** Siempre. Sin excepciones.
4. **Si el saliente dejó algo a medias, el entrante decide:** terminar lo dejado o empezar lo siguiente. No reescribir lo del otro.
5. **Si encuentran un bug del otro, no lo "arreglan en silencio":** lo marcan en `HANDOFF.md` y consultan en grupo de chat.

---

## Comunicación entre relevos

Tengan un canal de comunicación asíncrona (WhatsApp, Signal, Telegram). Para:
- "Estoy entrando al turno"
- "Estoy saliendo, ojo con X"
- "Encontré un bug, lo dejé documentado"
- "Acabamos el bloque 3, listos para bloque 4"

**NO uses ese canal para discutir arquitectura.** Eso va en `HANDOFF.md` y en commits.

---

## Plan B priorizado por bloque

| Si llegas tarde en bloque... | Cortas... |
|------------------------------|-----------|
| 1 (datos) | Usas datos sintéticos marcados como demo |
| 2 (backend) | Solo 1 endpoint funcionando + reporte hardcoded |
| 3 (frontend) | UI muy simple sin animaciones |
| 4 (conexión) | Solo Topolobampo, cortas Tula |
| 5 (pulido) | Cortas bot de Telegram, mantienes pulido |
| 6 (deploy) | Backend con ngrok, frontend en Vercel |
| 7 (ensayo) | 2 ensayos en lugar de 4 |

## Lo que NO se corta nunca

- Mapa con hexágonos reales de Sentinel-5P sobre Topolobampo
- Al menos 1 reporte generado por Claude API
- Caso Topolobampo en el pitch con cifras verificadas
- URL pública del demo
- Pitch de 3 minutos cronometrado

---

## Cuando termines un bloque

```bash
git add -A
git commit -m "bloque N: descripción"
git tag bloque-N
git push --tags
```

Te da puntos de retorno por si rompes algo después.

Y respira 5 minutos antes del siguiente bloque. Tu cabeza necesita pausa, especialmente porque vas a dormir y trabajar en paralelo.
