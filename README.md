# AireLibre LATAM 🌎

> Monitor independiente de polución industrial y riesgo ambiental para comunidades vulnerables en Latinoamérica.

**Hackathon track:** Environment & Climate Risk
**Caso ancla:** Topolobampo, Sinaloa (planta de amoniaco verde de Transition Industries / GPO Industrial cerca del sitio Ramsar Bahía Santa María).

## El problema

Los gobiernos y empresas no monitorean ni exponen adecuadamente el daño ambiental que las industrias causan a comunidades cercanas. La información existe en datos satelitales públicos (Sentinel-5P, OpenAQ, FIRMS) y registros oficiales (MIA-R en SEMARNAT), pero está fragmentada, es inaccesible para no-técnicos, y nadie cruza estas fuentes para alertar a comunidades en riesgo.

## La solución

AireLibre cruza emisiones satelitales (NO₂, SO₂, CH₄ de Sentinel-5P), calidad del aire en superficie (OpenAQ), proyectos industriales registrados (MIA-R), y geografía de comunidades vulnerables (escuelas, hospitales, áreas protegidas) para producir:

1. **Mapa público** con índice de riesgo georreferenciado por hexágonos H3.
2. **Reportes narrativos automáticos** generados por Claude API en español accesible.
3. **Alertas vía Telegram** cuando hexágonos cruzan umbrales o se aprueban proyectos cerca de comunidades.

## Zonas piloto

1. **Topolobampo, Sinaloa** — caso ancla
2. **Tula, Hidalgo** — refinería + cementeras
3. **Coatzacoalcos, Veracruz** — corredor petroquímico

## Arquitectura

```
[Sentinel-5P]──┐
[OpenAQ]───────┼──> [Pipeline Python] ──> [Supabase Postgres+PostGIS]
[MIA-R SEMARNAT]──┘                              │
                                                 ▼
                                         [FastAPI backend]
                                          /      |       \
                              [Claude API]  [Telegram bot]  [Next.js frontend]
                              (reportes)    (alertas)        (mapa público)
```

## Stack

| Capa | Tecnología |
|------|------------|
| Frontend | Next.js 14 + Tailwind + shadcn/ui (generado con v0) |
| Mapa | MapLibre GL JS + deck.gl + h3-js |
| Backend | FastAPI + Python 3.11 |
| BD | Supabase (Postgres + PostGIS) |
| Datos satelitales | Google Earth Engine + geemap |
| LLM | Claude Sonnet 4.5 vía API |
| Hosting | Vercel (frontend) + Railway (backend) |
| Alertas | Telegram Bot API |

## Estructura del repo

```
airelibre/
├── docs/              # Documentación, setup, casos ancla
├── data-pipeline/     # Ingestores Earth Engine, OpenAQ, MIA-R
├── backend/           # FastAPI + lógica de riesgo + integración Claude
├── frontend/          # Next.js + mapa + dashboard
├── prompts/           # Prompts versionados para Claude y v0
└── README.md
```

## Asignación de roles

- **Persona 1 — Data:** pipeline Earth Engine + OpenAQ + scraper MIA-R + esquema Supabase
- **Persona 2 — Backend:** FastAPI + lógica de índice de riesgo + integración Claude API + bot Telegram
- **Persona 3 — Frontend:** Next.js + MapLibre + dashboard + integración con backend
- **Persona 4 (si aplica) — Producto/Demo:** investigación caso Topolobampo, guión pitch, video demo, deck

## Setup inicial (TODOS, primeros 30 min)

Ver `docs/SETUP.md`.

## Plan hora por hora

Ver `docs/PLAN_48H.md`.
