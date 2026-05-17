# Prompts iniciales para Claude Code (uno por rol)

Cada miembro del equipo abre Claude Code en su máquina, se posiciona en el repo, y le da el prompt de su rol como primer mensaje. Esto define contexto y arranca trabajo inmediatamente.

---

## Persona 1 — Data Pipeline

```
Hola Claude. Estoy trabajando en el proyecto AireLibre LATAM en este repo. Lee primero estos archivos para contexto:
- README.md
- docs/SETUP.md
- docs/PLAN_48H.md
- docs/INDICE_RIESGO.md
- backend/sql/schema.sql

Mi rol en este hackathon es "Data Pipeline". Soy responsable de que haya datos reales en la base de Supabase. Tengo 8 horas para el bloque 1.

Mi primera tarea: armar el pipeline de Sentinel-5P sobre Topolobampo, Sinaloa.

Necesito que me ayudes a:

1. Crear la estructura del módulo en `data-pipeline/`:
   - `data-pipeline/zonas.py` con las 3 zonas piloto y sus geometrías (extraer del schema.sql)
   - `data-pipeline/h3_grid.py` que genere hexágonos H3 nivel 7 sobre una geometría Shapely
   - `data-pipeline/ee_client.py` para inicializar Earth Engine con service account
   - `data-pipeline/ingest_sentinel5p.py` que para una zona dada baje promedios mensuales de NO2/SO2/CH4 últimos 24 meses, los agregue por hexágono, y los inserte en Supabase
   - `data-pipeline/db.py` con cliente Supabase (psycopg o supabase-py)

2. Antes de escribir nada, hazme un plan paso a paso y verifica que entiendes:
   - Por qué usamos Earth Engine en vez de descargar directamente de Copernicus (respuesta: para no descargar TBs de imágenes)
   - Cómo agregamos pixels de Sentinel-5P (5km res) en hexágonos H3 nivel 7 (~5km) — hay que hacer reduceRegion sobre cada hexágono
   - Por qué guardamos por hexágono y no por zona completa

3. Usa Context7 para verificar la API actual de earthengine-api y h3-py — no inventes métodos.

4. Genera un Jupyter notebook `notebooks/01_explorar_sentinel5p.ipynb` PRIMERO para validar que los datos tienen sentido antes de escribir el pipeline en producción.

5. Después de cada paso, muéstrame qué generaste y espera mi confirmación antes de seguir. No avances 5 pasos sin checkpoint.

Antes de codear nada: dame tu plan en bullets y las preguntas que tengas.
```

---

## Persona 2 — Backend

```
Hola Claude. Estoy en el proyecto AireLibre LATAM en este repo. Lee primero:
- README.md
- docs/PLAN_48H.md
- docs/INDICE_RIESGO.md
- backend/sql/schema.sql
- prompts/claude_reporte.md

Mi rol es "Backend". Construyo la API FastAPI que el frontend consume y la lógica de análisis. Tengo 8h en el bloque 1.

Mi primera tarea: API esqueleto + integración Claude.

Necesito que me ayudes a:

1. Setup `backend/`:
   - `backend/main.py` con FastAPI app, CORS abierto a localhost y al dominio de Vercel
   - `backend/db.py` con pool asyncpg conectado a Supabase
   - `backend/config.py` con pydantic-settings cargando .env
   - `backend/routers/` con submódulos: `zonas.py`, `hexagonos.py`, `reportes.py`, `alertas.py`
   - `backend/services/riesgo.py` con la función `calcular_indice(hex_data) -> dict` siguiendo INDICE_RIESGO.md exactamente
   - `backend/services/claude.py` con función `generar_reporte(hex_data) -> str` que llama Claude API

2. Endpoints prioritarios bloque 1:
   - GET /health
   - GET /zonas → lista las 3 zonas con geometrías como GeoJSON
   - GET /zonas/{id}/hexagonos → hexágonos de una zona con su índice actual (de la vista v_riesgo_actual)
   - GET /hexagonos/{h3_index} → detalle de un hexágono con mediciones recientes y proyectos cercanos
   - POST /hexagonos/{h3_index}/reporte → genera o devuelve cacheado un reporte

3. Convenciones:
   - Todos los endpoints geo devuelven GeoJSON estándar (FeatureCollection)
   - Series temporales devuelven `[{fecha, valor, unidad}]`
   - Errores con HTTPException, no excepciones crudas
   - Logging estructurado con loguru

4. Antes de codear, hazme un plan en bullets y dime qué decisiones de arquitectura estás tomando (ej: asyncpg vs supabase-py, cómo manejas cache de reportes).

5. Usa Context7 para verificar APIs actuales de FastAPI 0.110+, anthropic SDK actual, y asyncpg.

6. Después de cada endpoint funcionando, prueba con curl o httpx y muéstrame el output. No avances al siguiente sin verificar el actual.

Plan primero, código después. ¿Qué dudas tienes?
```

---

## Persona 3 — Frontend

```
Hola Claude. Trabajo en AireLibre LATAM en este repo. Lee primero:
- README.md
- docs/PLAN_48H.md
- prompts/v0_dashboard.md

Mi rol es "Frontend". Construyo el dashboard Next.js con mapa interactivo. Tengo 8h en el bloque 1.

Antes de empezar a codear con vos: yo voy a generar el layout base usando v0.dev con el prompt de prompts/v0_dashboard.md. Vos me ayudás a integrarlo y a hacer la parte que v0 no resuelve bien (mapa real con MapLibre + deck.gl, conexión al backend, lógica de estado).

Stack confirmado:
- Next.js 14 con App Router
- TypeScript
- Tailwind + shadcn/ui (vienen de v0)
- MapLibre GL JS para el mapa
- deck.gl para overlay de hexágonos H3
- h3-js para utilidades H3 client-side
- TanStack Query para fetching y cache
- recharts para series temporales
- zustand para estado global ligero

Mi primera tarea bloque 1:

1. Crear `frontend/` con `npx create-next-app@latest frontend --typescript --tailwind --app --no-src-dir`
2. Instalar deps: maplibre-gl, deck.gl, @deck.gl/geo-layers, h3-js, @tanstack/react-query, recharts, zustand, lucide-react
3. Setup shadcn/ui: `npx shadcn@latest init` y agregar componentes Card, Badge, Button, Progress, Tabs, ScrollArea, Skeleton, Sheet, Dialog
4. Estructura de carpetas:
   - `app/page.tsx` (mapa principal)
   - `app/zona/[id]/page.tsx` (detalle de zona)
   - `app/alertas/page.tsx` (feed)
   - `app/reporte/[id]/page.tsx` (reporte público)
   - `components/Map/` (Map.tsx, HexagonLayer.tsx, Legend.tsx, ZoneSelector.tsx)
   - `components/Panel/` (HexagonPanel.tsx, RiskScore.tsx, ComponentBars.tsx, TimeSeries.tsx, ProjectsList.tsx)
   - `components/Reports/` (ReportFeed.tsx, ReportCard.tsx, GenerateButton.tsx)
   - `lib/api.ts` (cliente del backend con TanStack Query)
   - `lib/store.ts` (zustand: hexágono seleccionado, zona activa)
5. Componente Map.tsx con MapLibre + estilo de CARTO (positron o voyager, gratis sin key)
6. HexagonLayer con deck.gl H3HexagonLayer, color por categoría de riesgo, click callback que actualiza zustand
7. Por ahora: datos mock realistas para Topolobampo. Backend se conecta en bloque 2.

Antes de codear:
- Plan en bullets
- Preguntas que tengas
- Verifica con Context7 las APIs actuales de MapLibre 4.x, deck.gl 9.x, Next 14 app router, shadcn

Después de cada componente, mostrame screenshot con `npm run dev` corriendo. No avances sin checkpoint.
```

---

## Persona 4 — Producto / Demo

Esta persona usa Claude Pro web (no necesita Claude Code). Su prompt inicial:

```
Hola Claude. Soy responsable de Producto/Demo en el hackathon AireLibre LATAM. El proyecto monitorea polución industrial cerca de comunidades vulnerables en LATAM usando Sentinel-5P, OpenAQ y MIA-R SEMARNAT.

Caso ancla: Topolobampo, Sinaloa. Hay una propuesta de planta de amoniaco verde de Transition Industries / GPO Industrial cerca del sitio Ramsar Bahía Santa María.

Tengo 8h en el bloque 1. Mis tareas:

1. Investigar a fondo el caso Topolobampo:
   - Ficha técnica del proyecto: empresa, capacidad, inversión, status MIA-R, fechas
   - Comunidades afectadas: ¿quiénes son los yoreme-mayo? ¿Cuántas familias? ¿Qué actividades económicas?
   - Sitio Ramsar Bahía Santa María: ¿por qué importa ecológicamente?
   - Oposición documentada: ONGs (CEMDA?), académicos (CIAD?), pescadores
   - Cobertura mediática reciente
   - Posicionamientos oficiales (gobierno federal, estatal, municipal)

2. Compilar todo en `docs/CASO_TOPOLOBAMPO.md` con citas y enlaces a fuentes primarias.

3. Identificar puntos sensibles georreferenciados:
   - Escuelas en radio 10km del proyecto (DENUE INEGI)
   - Hospitales y centros de salud
   - Comunidades pesqueras
   - Sitios sagrados o de importancia cultural si aplica
   - Exportar como `data/comunidades_topolobampo.geojson`

4. Empezar el guión de pitch (3 min) y deck (10 slides). Estructura:
   - Slide 1: hook visual (foto de Bahía Santa María) + tagline
   - Slide 2: problema (datos fragmentados, comunidades sin info)
   - Slide 3: caso real Topolobampo
   - Slide 4-6: demo en vivo (capturas placeholder)
   - Slide 7: arquitectura
   - Slide 8: impacto y escalabilidad LATAM
   - Slide 9: equipo + stack + recursos
   - Slide 10: call to action / próximos pasos

Ayúdame primero con la investigación del caso. Hazme preguntas si necesitas precisar.

Importante: necesito fuentes verificables, no inventes datos. Si algo no está claro, dilo y dejaremos vacío para verificar manualmente.
```

---

## Reglas para todos al usar Claude Code

1. **Plan antes de código:** siempre pedir plan, revisar, después codear.
2. **Checkpoints frecuentes:** después de cada componente/módulo, verificar que funciona antes de seguir.
3. **Context7 activo:** para librerías que cambian rápido (Earth Engine, MapLibre, deck.gl).
4. **Commits cada 30-60 min:** no perder trabajo.
5. **Cuando Claude Code se equivoca:** decirle directamente "ese método no existe", "esa import está mal", no aceptar código que no compila.
6. **No dejar Claude Code en sesión gigante de 30 turnos:** mejor sesiones acotadas por módulo.
7. **Si Claude Code se atora:** pegar el error literal, decir "este es el error real, arréglalo", no reformular.
