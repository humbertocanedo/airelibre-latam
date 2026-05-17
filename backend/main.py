"""
AireLibre LATAM - Backend FastAPI
"""

import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import asyncpg

from services.riesgo import HexagonoInput, calcular_indice
from services.claude import generar_reporte


# ============================================================
# Lifespan: pool de conexiones
# ============================================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    database_url = os.getenv('DATABASE_URL')
    if not database_url:
        raise RuntimeError("DATABASE_URL no está en .env")

    app.state.db = await asyncpg.create_pool(
        database_url,
        min_size=1,
        max_size=5,
    )
    yield
    await app.state.db.close()


app = FastAPI(
    title="AireLibre LATAM API",
    description="Monitor independiente de polución industrial en Latinoamérica",
    version="0.1.0",
    lifespan=lifespan,
)

# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "https://airelibre-latam.vercel.app",  # ajustar al deploy real
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# Health
# ============================================================

@app.get("/health")
async def health():
    return {"status": "ok", "service": "airelibre-latam"}


# ============================================================
# Zonas
# ============================================================

@app.get("/zonas")
async def listar_zonas():
    """Lista las zonas piloto con geometrías como GeoJSON."""
    async with app.state.db.acquire() as conn:
        rows = await conn.fetch("""
            SELECT
                id, nombre, estado, pais, descripcion,
                centro_lat, centro_lon,
                ST_AsGeoJSON(geometria)::json AS geometria
            FROM zonas
            ORDER BY nombre
        """)

    return {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "id": row["id"],
                "geometry": row["geometria"],
                "properties": {
                    "id": row["id"],
                    "nombre": row["nombre"],
                    "estado": row["estado"],
                    "pais": row["pais"],
                    "descripcion": row["descripcion"],
                    "centro_lat": row["centro_lat"],
                    "centro_lon": row["centro_lon"],
                },
            }
            for row in rows
        ],
    }


@app.get("/zonas/{zona_id}/hexagonos")
async def hexagonos_de_zona(zona_id: str):
    """Hexágonos de una zona con su índice de riesgo actual."""
    async with app.state.db.acquire() as conn:
        rows = await conn.fetch("""
            SELECT
                h.h3_index,
                ST_AsGeoJSON(h.geometria)::json AS geometria,
                h.centro_lat, h.centro_lon,
                r.indice_total,
                r.categoria,
                r.componente_carga,
                r.componente_tendencia,
                r.componente_vulnerabilidad,
                r.componente_presion
            FROM hexagonos h
            LEFT JOIN LATERAL (
                SELECT *
                FROM indices_riesgo ir
                WHERE ir.h3_index = h.h3_index
                ORDER BY calculado_en DESC
                LIMIT 1
            ) r ON true
            WHERE h.zona_id = $1
        """, zona_id)

    if not rows:
        raise HTTPException(404, f"Zona '{zona_id}' no encontrada o sin hexágonos")

    return {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "id": row["h3_index"],
                "geometry": row["geometria"],
                "properties": {
                    "h3_index": row["h3_index"],
                    "centro_lat": row["centro_lat"],
                    "centro_lon": row["centro_lon"],
                    "indice_total": row["indice_total"],
                    "categoria": row["categoria"],
                    "componente_carga": row["componente_carga"],
                    "componente_tendencia": row["componente_tendencia"],
                    "componente_vulnerabilidad": row["componente_vulnerabilidad"],
                    "componente_presion": row["componente_presion"],
                },
            }
            for row in rows
        ],
    }


# ============================================================
# Hexágonos
# ============================================================

@app.get("/hexagonos/{h3_index}")
async def detalle_hexagono(h3_index: str):
    """Detalle completo de un hexágono: índice, mediciones recientes, proyectos."""
    async with app.state.db.acquire() as conn:
        hex_row = await conn.fetchrow("""
            SELECT
                h.*,
                ST_AsGeoJSON(h.geometria)::json AS geom_json,
                z.nombre AS zona_nombre,
                z.estado AS zona_estado,
                z.descripcion AS zona_descripcion
            FROM hexagonos h
            JOIN zonas z ON z.id = h.zona_id
            WHERE h.h3_index = $1
        """, h3_index)

        if not hex_row:
            raise HTTPException(404, f"Hexágono {h3_index} no encontrado")

        riesgo = await conn.fetchrow("""
            SELECT *
            FROM indices_riesgo
            WHERE h3_index = $1
            ORDER BY calculado_en DESC
            LIMIT 1
        """, h3_index)

        mediciones = await conn.fetch("""
            SELECT fecha, contaminante, valor, unidad
            FROM mediciones
            WHERE h3_index = $1
              AND fecha >= NOW() - INTERVAL '12 months'
            ORDER BY fecha
        """, h3_index)

        # proyectos en radio 5km del centro del hexágono
        proyectos = await conn.fetch("""
            SELECT id, nombre, empresa, sector, estado_proyecto,
                   fecha_ingreso, fecha_resolucion, descripcion, enlace_oficial
            FROM proyectos_industriales
            WHERE ST_DWithin(
                geometria::geography,
                ST_SetSRID(ST_MakePoint($1, $2), 4326)::geography,
                5000
            )
            ORDER BY fecha_ingreso DESC NULLS LAST
        """, hex_row["centro_lon"], hex_row["centro_lat"])

    return {
        "h3_index": h3_index,
        "geometria": hex_row["geom_json"],
        "zona": {
            "id": hex_row["zona_id"],
            "nombre": hex_row["zona_nombre"],
            "estado": hex_row["zona_estado"],
            "descripcion": hex_row["zona_descripcion"],
        },
        "centro": {"lat": hex_row["centro_lat"], "lon": hex_row["centro_lon"]},
        "contexto": {
            "poblacion": hex_row["poblacion"],
            "escuelas_5km": hex_row["escuelas_5km"],
            "hospitales_5km": hex_row["hospitales_5km"],
            "area_protegida": hex_row["area_protegida"],
            "proyectos_mia": hex_row["proyectos_mia"],
        },
        "riesgo": dict(riesgo) if riesgo else None,
        "mediciones": [dict(m) for m in mediciones],
        "proyectos": [dict(p) for p in proyectos],
    }


# ============================================================
# Reportes
# ============================================================

@app.post("/hexagonos/{h3_index}/reporte")
async def generar_o_obtener_reporte(h3_index: str):
    """
    Genera un reporte para el hexágono o devuelve el cacheado del día.
    """
    async with app.state.db.acquire() as conn:
        # ¿Hay reporte cacheado de hoy?
        cached = await conn.fetchrow("""
            SELECT id, titulo, contenido_md, creado_en
            FROM reportes
            WHERE h3_index = $1
              AND tipo = 'hexagono'
              AND creado_en >= CURRENT_DATE
            ORDER BY creado_en DESC
            LIMIT 1
        """, h3_index)

        if cached:
            return {
                "id": cached["id"],
                "titulo": cached["titulo"],
                "contenido_md": cached["contenido_md"],
                "creado_en": cached["creado_en"].isoformat(),
                "cached": True,
            }

        # No hay cache: armamos contexto y llamamos Claude
        # (esta parte se completa cuando el pipeline de datos esté listo)
        raise HTTPException(
            501,
            "Generación de reporte aún no implementada. Esperando datos del pipeline.",
        )


@app.get("/reportes/recientes")
async def reportes_recientes(limit: int = 20):
    """Feed público de reportes generados recientemente."""
    async with app.state.db.acquire() as conn:
        rows = await conn.fetch("""
            SELECT id, h3_index, zona_id, tipo, titulo,
                   indice_snapshot, creado_en
            FROM reportes
            WHERE publico = true
            ORDER BY creado_en DESC
            LIMIT $1
        """, limit)

    return [dict(r) for r in rows]


@app.get("/reportes/{reporte_id}")
async def detalle_reporte(reporte_id: int):
    async with app.state.db.acquire() as conn:
        row = await conn.fetchrow("""
            SELECT * FROM reportes WHERE id = $1 AND publico = true
        """, reporte_id)
    if not row:
        raise HTTPException(404, "Reporte no encontrado")
    return dict(row)


# ============================================================
# Alertas
# ============================================================

@app.get("/alertas/recientes")
async def alertas_recientes(limit: int = 50):
    """Feed de alertas recientes."""
    async with app.state.db.acquire() as conn:
        rows = await conn.fetch("""
            SELECT a.*, z.nombre AS zona_nombre
            FROM alertas a
            LEFT JOIN zonas z ON z.id = a.zona_id
            ORDER BY a.creado_en DESC
            LIMIT $1
        """, limit)
    return [dict(r) for r in rows]


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=True,
    )
