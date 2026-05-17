"""
Servicio de cálculo del Índice de Riesgo Ambiental.
Implementa la fórmula definida en docs/INDICE_RIESGO.md.

Mantenerlo simple, transparente y testeable.
"""

from dataclasses import dataclass
from typing import Literal


# ============================================================
# Constantes (umbrales referencia)
# ============================================================

# Sentinel-5P NO2 en µmol/m² — estos son ÓRDENES DE MAGNITUD aproximados
# para LATAM. Ajustar con datos reales del baseline regional.
NO2_REF_UMOL_M2 = 40
SO2_REF_UMOL_M2 = 20
PM25_REF_UG_M3 = 5  # guía OMS 2021 anual


# ============================================================
# Estructuras
# ============================================================

@dataclass
class HexagonoInput:
    """Datos de entrada para calcular el índice de un hexágono."""
    h3_index: str
    no2_actual: float | None = None       # µmol/m²
    no2_baseline: float | None = None     # µmol/m²
    so2_actual: float | None = None       # µmol/m²
    ch4_actual: float | None = None       # ppb
    pm25_superficie: float | None = None  # µg/m³
    poblacion: int = 0
    escuelas_5km: int = 0
    hospitales_5km: int = 0
    area_protegida_5km: bool = False
    proyectos_mia_5km: int = 0


@dataclass
class IndiceResultado:
    indice_total: float
    categoria: Literal['bajo', 'moderado', 'alto', 'crítico']
    componente_carga: float
    componente_tendencia: float
    componente_vulnerabilidad: float
    componente_presion: float
    valores_brutos: dict


# ============================================================
# Componentes del índice
# ============================================================

def componente_carga(
    no2: float | None,
    so2: float | None,
    pm25: float | None,
) -> float:
    """
    Componente 1: Carga contaminante actual vs. referencias.
    Score 0-100, donde 100 = muy por encima de referencias.
    """
    if no2 is None and so2 is None and pm25 is None:
        return 0.0

    score_no2 = min(100, (no2 / NO2_REF_UMOL_M2) * 50) if no2 else None
    score_so2 = min(100, (so2 / SO2_REF_UMOL_M2) * 50) if so2 else None
    score_pm25 = min(100, (pm25 / PM25_REF_UG_M3) * 50) if pm25 else None

    componentes = []
    pesos = []

    if score_no2 is not None:
        componentes.append(score_no2)
        pesos.append(0.4 if score_pm25 is not None else 0.6)
    if score_so2 is not None:
        componentes.append(score_so2)
        pesos.append(0.3 if score_pm25 is not None else 0.4)
    if score_pm25 is not None:
        componentes.append(score_pm25)
        pesos.append(0.3)

    if not componentes:
        return 0.0

    # Renormalizar pesos
    total_peso = sum(pesos)
    pesos = [p / total_peso for p in pesos]

    return sum(c * p for c, p in zip(componentes, pesos))


def componente_tendencia(
    actual: float | None,
    baseline: float | None,
) -> float:
    """
    Componente 2: Cambio relativo vs. baseline histórico.
    50 = sin cambio, >50 = empeoró, <50 = mejoró.
    """
    if actual is None or baseline is None or baseline == 0:
        return 50.0

    cambio_pct = ((actual - baseline) / baseline) * 100
    return max(0.0, min(100.0, 50 + cambio_pct))


def componente_vulnerabilidad(
    poblacion: int,
    escuelas: int,
    hospitales: int,
    area_protegida: bool,
) -> float:
    """
    Componente 3: Cuánta gente sensible o ecosistema importante hay expuesto.
    """
    score = 0.0

    # Densidad poblacional (hasta 40 puntos)
    score += min(40.0, (poblacion / 10000) * 10)

    # Escuelas (hasta 20 puntos)
    score += min(20.0, escuelas * 4)

    # Hospitales (hasta 20 puntos)
    score += min(20.0, hospitales * 5)

    # Área protegida (20 puntos fijos)
    if area_protegida:
        score += 20.0

    return min(100.0, score)


def componente_presion_industrial(proyectos_mia: int) -> float:
    """
    Componente 4: Cuántos proyectos industriales aprobados o en evaluación cerca.
    """
    return min(100.0, proyectos_mia * 30.0)


# ============================================================
# Categorización
# ============================================================

def categorizar(indice: float) -> Literal['bajo', 'moderado', 'alto', 'crítico']:
    if indice < 25:
        return 'bajo'
    if indice < 50:
        return 'moderado'
    if indice < 75:
        return 'alto'
    return 'crítico'


# ============================================================
# Cálculo principal
# ============================================================

def calcular_indice(hex_input: HexagonoInput) -> IndiceResultado:
    """
    Calcula el índice de riesgo compuesto para un hexágono.

    Pesos justificados (docs/INDICE_RIESGO.md):
    - Carga contaminante: 35% (realidad medible actual)
    - Tendencia: 20% (señal de deterioro)
    - Vulnerabilidad: 30% (gente expuesta)
    - Presión industrial: 15% (riesgo prospectivo)
    """
    c1 = componente_carga(
        hex_input.no2_actual,
        hex_input.so2_actual,
        hex_input.pm25_superficie,
    )
    c2 = componente_tendencia(hex_input.no2_actual, hex_input.no2_baseline)
    c3 = componente_vulnerabilidad(
        hex_input.poblacion,
        hex_input.escuelas_5km,
        hex_input.hospitales_5km,
        hex_input.area_protegida_5km,
    )
    c4 = componente_presion_industrial(hex_input.proyectos_mia_5km)

    indice = 0.35 * c1 + 0.20 * c2 + 0.30 * c3 + 0.15 * c4

    return IndiceResultado(
        indice_total=round(indice, 1),
        categoria=categorizar(indice),
        componente_carga=round(c1, 1),
        componente_tendencia=round(c2, 1),
        componente_vulnerabilidad=round(c3, 1),
        componente_presion=round(c4, 1),
        valores_brutos={
            'no2_actual': hex_input.no2_actual,
            'no2_baseline': hex_input.no2_baseline,
            'so2_actual': hex_input.so2_actual,
            'ch4_actual': hex_input.ch4_actual,
            'pm25_superficie': hex_input.pm25_superficie,
            'poblacion': hex_input.poblacion,
            'escuelas_5km': hex_input.escuelas_5km,
            'hospitales_5km': hex_input.hospitales_5km,
            'area_protegida_5km': hex_input.area_protegida_5km,
            'proyectos_mia_5km': hex_input.proyectos_mia_5km,
        },
    )


# ============================================================
# Tests rápidos
# ============================================================

if __name__ == '__main__':
    # Caso Topolobampo (esperamos índice alto)
    topolobampo = HexagonoInput(
        h3_index='8748c6c5fffffff',
        no2_actual=38,
        no2_baseline=22,
        so2_actual=12,
        ch4_actual=1895,
        pm25_superficie=None,
        poblacion=12400,
        escuelas_5km=8,
        hospitales_5km=2,
        area_protegida_5km=True,  # Sitio Ramsar
        proyectos_mia_5km=3,
    )
    resultado = calcular_indice(topolobampo)
    print(f"\n[Topolobampo cerca Ramsar]")
    print(f"  Índice: {resultado.indice_total} ({resultado.categoria})")
    print(f"  Componentes: carga={resultado.componente_carga}, "
          f"tendencia={resultado.componente_tendencia}, "
          f"vuln={resultado.componente_vulnerabilidad}, "
          f"presión={resultado.componente_presion}")

    # Caso rural sin proyectos (esperamos bajo)
    rural = HexagonoInput(
        h3_index='8748c6c5fffffff',
        no2_actual=8,
        no2_baseline=7,
        so2_actual=2,
        poblacion=400,
        escuelas_5km=1,
        hospitales_5km=0,
        area_protegida_5km=False,
        proyectos_mia_5km=0,
    )
    resultado_rural = calcular_indice(rural)
    print(f"\n[Hexágono rural sin proyectos]")
    print(f"  Índice: {resultado_rural.indice_total} ({resultado_rural.categoria})")
