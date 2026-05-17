"""
Cliente Earth Engine para AireLibre LATAM.
Inicializa Earth Engine con service account y expone helpers de alto nivel.

Uso:
    from data_pipeline.ee_client import init_ee, sentinel5p_para_zona

    init_ee()
    df = sentinel5p_para_zona(
        zona_id='topolobampo',
        contaminante='NO2',
        fecha_inicio='2024-01-01',
        fecha_fin='2024-04-01'
    )
"""

import os
import json
from datetime import date, timedelta
from typing import Literal

import ee
import pandas as pd


# ============================================================
# Inicialización
# ============================================================

def init_ee() -> None:
    """
    Inicializa Earth Engine usando service account JSON o credenciales por defecto.

    Variables de entorno esperadas:
    - GEE_SERVICE_ACCOUNT_JSON: path al archivo JSON o el JSON inline
    - GEE_PROJECT_ID: ID del proyecto Google Cloud
    """
    project_id = os.getenv('GEE_PROJECT_ID')
    if not project_id:
        raise RuntimeError("GEE_PROJECT_ID no está en .env")

    sa_json = os.getenv('GEE_SERVICE_ACCOUNT_JSON')

    if sa_json:
        # Puede ser path a archivo o JSON inline
        if os.path.isfile(sa_json):
            credentials = ee.ServiceAccountCredentials(
                email=None,
                key_file=sa_json
            )
        else:
            sa_data = json.loads(sa_json)
            credentials = ee.ServiceAccountCredentials(
                email=sa_data['client_email'],
                key_data=sa_json
            )
        ee.Initialize(credentials, project=project_id)
    else:
        # Fallback a credenciales del usuario (earthengine authenticate)
        ee.Initialize(project=project_id)

    print(f"✓ Earth Engine inicializado | proyecto: {project_id}")


# ============================================================
# Configuración Sentinel-5P
# ============================================================

# Mapeo de contaminante → colección + banda
SENTINEL5P_PRODUCTOS = {
    'NO2': {
        'coleccion': 'COPERNICUS/S5P/OFFL/L3_NO2',
        'banda': 'tropospheric_NO2_column_number_density',
        'unidad': 'mol/m^2',
        'factor': 1e6,  # convertir a µmol/m²
        'unidad_final': 'µmol/m²',
    },
    'SO2': {
        'coleccion': 'COPERNICUS/S5P/OFFL/L3_SO2',
        'banda': 'SO2_column_number_density',
        'unidad': 'mol/m^2',
        'factor': 1e6,
        'unidad_final': 'µmol/m²',
    },
    'CH4': {
        'coleccion': 'COPERNICUS/S5P/OFFL/L3_CH4',
        'banda': 'CH4_column_volume_mixing_ratio_dry_air',
        'unidad': 'ppb',
        'factor': 1.0,
        'unidad_final': 'ppb',
    },
    'CO': {
        'coleccion': 'COPERNICUS/S5P/OFFL/L3_CO',
        'banda': 'CO_column_number_density',
        'unidad': 'mol/m^2',
        'factor': 1e3,  # a mmol/m²
        'unidad_final': 'mmol/m²',
    },
}


# ============================================================
# Funciones principales
# ============================================================

def sentinel5p_promedio_periodo(
    geometria_ee: ee.Geometry,
    contaminante: Literal['NO2', 'SO2', 'CH4', 'CO'],
    fecha_inicio: str,
    fecha_fin: str,
    escala_metros: int = 7000,  # nativa Sentinel-5P
) -> dict | None:
    """
    Calcula promedio de un contaminante sobre una geometría en un periodo.

    Returns dict con {valor, unidad, n_imagenes, fecha_inicio, fecha_fin}
    o None si no hay datos.
    """
    cfg = SENTINEL5P_PRODUCTOS[contaminante]

    coleccion = (
        ee.ImageCollection(cfg['coleccion'])
        .filterDate(fecha_inicio, fecha_fin)
        .filterBounds(geometria_ee)
        .select(cfg['banda'])
    )

    n_imagenes = coleccion.size().getInfo()
    if n_imagenes == 0:
        return None

    promedio = coleccion.mean()

    stats = promedio.reduceRegion(
        reducer=ee.Reducer.mean(),
        geometry=geometria_ee,
        scale=escala_metros,
        maxPixels=1e9,
        bestEffort=True,
    ).getInfo()

    valor_raw = stats.get(cfg['banda'])
    if valor_raw is None:
        return None

    return {
        'valor': float(valor_raw) * cfg['factor'],
        'unidad': cfg['unidad_final'],
        'n_imagenes': n_imagenes,
        'fecha_inicio': fecha_inicio,
        'fecha_fin': fecha_fin,
    }


def sentinel5p_serie_mensual(
    geometria_ee: ee.Geometry,
    contaminante: Literal['NO2', 'SO2', 'CH4', 'CO'],
    fecha_inicio: str,
    fecha_fin: str,
) -> pd.DataFrame:
    """
    Devuelve DataFrame con promedio mensual del contaminante.

    Columnas: fecha, valor, unidad, n_imagenes
    """
    cfg = SENTINEL5P_PRODUCTOS[contaminante]

    inicio = pd.to_datetime(fecha_inicio)
    fin = pd.to_datetime(fecha_fin)

    filas = []
    cursor = inicio.replace(day=1)

    while cursor < fin:
        siguiente = (cursor + pd.offsets.MonthEnd(1)).normalize() + pd.Timedelta(days=1)
        resultado = sentinel5p_promedio_periodo(
            geometria_ee=geometria_ee,
            contaminante=contaminante,
            fecha_inicio=cursor.strftime('%Y-%m-%d'),
            fecha_fin=siguiente.strftime('%Y-%m-%d'),
        )
        if resultado:
            filas.append({
                'fecha': cursor.strftime('%Y-%m-01'),
                'valor': resultado['valor'],
                'unidad': resultado['unidad'],
                'n_imagenes': resultado['n_imagenes'],
            })
        cursor = siguiente

    return pd.DataFrame(filas)


def hexagonos_a_geometrias_ee(hexagonos_h3: list[str]) -> list[tuple[str, ee.Geometry]]:
    """
    Convierte lista de H3 indices a (h3_index, ee.Geometry).
    Requiere h3-py.
    """
    import h3

    resultado = []
    for h3_idx in hexagonos_h3:
        # h3.cell_to_boundary devuelve [(lat, lon), ...]
        boundary = h3.cell_to_boundary(h3_idx)
        # ee.Geometry.Polygon espera [[lon, lat], ...]
        coords = [[lon, lat] for lat, lon in boundary]
        coords.append(coords[0])  # cerrar polígono
        geom = ee.Geometry.Polygon([coords])
        resultado.append((h3_idx, geom))

    return resultado


def sentinel5p_por_hexagonos(
    hexagonos_h3: list[str],
    contaminante: Literal['NO2', 'SO2', 'CH4', 'CO'],
    fecha_inicio: str,
    fecha_fin: str,
) -> pd.DataFrame:
    """
    Para cada hexágono H3, calcula el promedio del contaminante en el periodo.

    Devuelve DataFrame con: h3_index, valor, unidad, n_imagenes, fecha_inicio, fecha_fin
    """
    pares = hexagonos_a_geometrias_ee(hexagonos_h3)

    filas = []
    for h3_idx, geom in pares:
        resultado = sentinel5p_promedio_periodo(
            geometria_ee=geom,
            contaminante=contaminante,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
        )
        if resultado:
            filas.append({
                'h3_index': h3_idx,
                'contaminante': contaminante.lower(),
                **resultado,
            })

    return pd.DataFrame(filas)


# ============================================================
# Helpers de alto nivel para el pipeline
# ============================================================

def datos_actuales_y_baseline(
    hexagonos_h3: list[str],
    contaminante: str = 'NO2',
    meses_actual: int = 3,
    años_baseline: int = 3,
) -> pd.DataFrame:
    """
    Para cada hexágono, devuelve valor 'actual' (últimos N meses) y 'baseline' (mismo
    periodo hace M años). Útil para componente de tendencia.
    """
    hoy = date.today()
    actual_fin = hoy.strftime('%Y-%m-%d')
    actual_ini = (hoy - timedelta(days=30 * meses_actual)).strftime('%Y-%m-%d')

    baseline_fin = (hoy.replace(year=hoy.year - años_baseline)).strftime('%Y-%m-%d')
    baseline_ini = ((hoy - timedelta(days=30 * meses_actual))
                    .replace(year=hoy.year - años_baseline)).strftime('%Y-%m-%d')

    df_actual = sentinel5p_por_hexagonos(
        hexagonos_h3, contaminante, actual_ini, actual_fin
    ).rename(columns={'valor': 'valor_actual'})

    df_baseline = sentinel5p_por_hexagonos(
        hexagonos_h3, contaminante, baseline_ini, baseline_fin
    ).rename(columns={'valor': 'valor_baseline'})

    df = df_actual[['h3_index', 'valor_actual']].merge(
        df_baseline[['h3_index', 'valor_baseline']],
        on='h3_index',
        how='outer',
    )
    df['contaminante'] = contaminante.lower()
    df['cambio_pct'] = ((df['valor_actual'] - df['valor_baseline'])
                        / df['valor_baseline'] * 100).round(1)

    return df


# ============================================================
# Test rápido
# ============================================================

if __name__ == '__main__':
    init_ee()

    # Prueba sobre Topolobampo (~5x5km box)
    geom_test = ee.Geometry.Rectangle([-109.10, 25.55, -109.00, 25.65])

    print("\nProbando NO2 sobre Topolobampo (últimos 3 meses)...")
    res = sentinel5p_promedio_periodo(
        geometria_ee=geom_test,
        contaminante='NO2',
        fecha_inicio='2026-01-01',
        fecha_fin='2026-04-01',
    )
    print(res)

    print("\nSerie mensual NO2 últimos 12 meses...")
    df = sentinel5p_serie_mensual(
        geometria_ee=geom_test,
        contaminante='NO2',
        fecha_inicio='2025-04-01',
        fecha_fin='2026-04-01',
    )
    print(df)
