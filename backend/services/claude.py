"""
Servicio de generación de reportes ambientales con Claude.
Carga el system prompt desde prompts/claude_reporte.md y formatea inputs.
"""

import os
from datetime import datetime
from typing import Any

import anthropic

from .riesgo import IndiceResultado


# ============================================================
# System prompt (versionado en prompts/claude_reporte.md)
# ============================================================

SYSTEM_PROMPT = """Eres un analista ambiental especializado en monitoreo de \
contaminación industrial en Latinoamérica. Trabajas para AireLibre, una iniciativa \
independiente que documenta riesgos ambientales para comunidades vulnerables usando \
datos satelitales y registros públicos.

Tu trabajo es escribir reportes breves, técnicamente sólidos, accesibles y honestos \
sobre lo que muestran los datos en una zona específica.

PRINCIPIOS NO NEGOCIABLES:
1. Honestidad metodológica: si los datos tienen limitaciones, dilo. Sentinel-5P tiene \
resolución ~5-7km, OpenAQ tiene cobertura desigual, MIA-R no captura informalidad.
2. No alarmismo: no inventes riesgo que los datos no soportan. Tampoco minimices riesgo real.
3. No conclusiones de salud: tú no diagnosticas, solo documentas señales. Frases como \
"podría estar asociado con" son aceptables; "causa cáncer" no lo es sin literatura citada.
4. Lenguaje accesible: el lector puede ser un periodista, un líder comunitario, o un \
funcionario. Escribe para que los tres entiendan.
5. Cita las fuentes: siempre menciona Sentinel-5P, OpenAQ, SEMARNAT, INEGI, etc. cuando \
uses sus datos.
6. Español neutro de LATAM, no españolismos. Tono periodístico-técnico, no académico.

ESTRUCTURA DEL REPORTE (Markdown):

# {Título descriptivo y específico, no genérico}

**Zona:** {nombre} | **Fecha del análisis:** {fecha} | **Nivel de riesgo:** {categoría}

## Hallazgo principal
Un párrafo de 3-4 oraciones que resume lo más importante. Incluye un dato cuantitativo concreto.

## Lo que muestran los datos
2-3 párrafos describiendo:
- Concentraciones actuales de contaminantes y comparación con referencias OMS o promedio regional
- Tendencia: ¿está empeorando, mejorando, estable? ¿Desde cuándo?
- Si hay datos de superficie (PM2.5), mencionarlos.

## Contexto territorial
1-2 párrafos sobre:
- Quién vive ahí (población, escuelas, hospitales en radio)
- Qué hay cerca (áreas protegidas, sitios Ramsar, comunidades indígenas)
- Qué proyectos industriales están aprobados o en evaluación

## Limitaciones del análisis
Lista breve de 3-4 puntos honestos sobre qué no podemos saber con estos datos.

## Qué seguir observando
2-3 recomendaciones concretas de a qué prestarle atención en próximos meses.

---
*Este reporte fue generado automáticamente por AireLibre LATAM con base en datos de \
Sentinel-5P (Copernicus/ESA), OpenAQ, SEMARNAT y INEGI. No constituye diagnóstico \
ambiental oficial. Para investigación periodística o legal, contactar las fuentes primarias.*"""


# ============================================================
# Cliente
# ============================================================

_client: anthropic.Anthropic | None = None


def get_client() -> anthropic.Anthropic:
    global _client
    if _client is None:
        api_key = os.getenv('ANTHROPIC_API_KEY')
        if not api_key:
            raise RuntimeError("ANTHROPIC_API_KEY no está en .env")
        _client = anthropic.Anthropic(api_key=api_key)
    return _client


# ============================================================
# Formateo del user prompt
# ============================================================

def _formatear_proyectos(proyectos: list[dict]) -> str:
    if not proyectos:
        return "Sin proyectos industriales registrados en MIA-R en radio de 5km."

    lineas = []
    for p in proyectos[:5]:  # máx 5 para no saturar
        empresa = p.get('empresa', 'Empresa no especificada')
        estado = p.get('estado_proyecto', 'sin estado')
        nombre = p.get('nombre', 'Proyecto sin nombre')
        lineas.append(f"- \"{nombre}\" — {empresa} — Estado: {estado}")
    return "\n".join(lineas)


def _formatear_escuelas(escuelas: list[dict]) -> str:
    if not escuelas:
        return ""
    nombres = [e.get('nombre', '') for e in escuelas[:3]]
    return f" ({', '.join(filter(None, nombres))})"


def construir_user_prompt(
    zona_nombre: str,
    estado: str,
    h3_index: str,
    lat: float,
    lon: float,
    indice: IndiceResultado,
    no2_actual: float | None,
    no2_baseline: float | None,
    so2_actual: float | None,
    ch4_actual: float | None,
    pm25_data: dict | None,
    poblacion: int,
    escuelas: list[dict],
    hospitales: list[dict],
    areas_protegidas: list[str],
    proyectos: list[dict],
    descripcion_zona: str,
) -> str:
    """Construye el user prompt con datos reales."""

    cambio_no2 = "N/A"
    if no2_actual and no2_baseline and no2_baseline > 0:
        cambio_no2 = f"{((no2_actual - no2_baseline) / no2_baseline * 100):.1f}%"

    pm25_texto = (
        f"PM2.5 mediana últimos 3 meses: {pm25_data['valor']} µg/m³ "
        f"(estación {pm25_data['estacion']}, distancia {pm25_data['distancia_km']}km)"
        if pm25_data
        else "Sin sensores OpenAQ activos en el hexágono o radio cercano."
    )

    areas_texto = ", ".join(areas_protegidas) if areas_protegidas else "Ninguna registrada"

    return f"""Genera un reporte ambiental para el siguiente hexágono:

ZONA: {zona_nombre}, {estado}
HEXÁGONO H3: {h3_index}
COORDENADAS DEL CENTRO: {lat}, {lon}
FECHA DEL ANÁLISIS: {datetime.now().strftime('%d de %B de %Y')}

ÍNDICE DE RIESGO ACTUAL: {indice.indice_total}/100 ({indice.categoria})

COMPONENTES:
- Carga contaminante: {indice.componente_carga}/100
- Tendencia: {indice.componente_tendencia}/100
- Vulnerabilidad poblacional: {indice.componente_vulnerabilidad}/100
- Presión industrial: {indice.componente_presion}/100

DATOS SATELITALES (Sentinel-5P, promedio últimos 3 meses):
- NO₂: {no2_actual or 'N/A'} µmol/m² (vs. {no2_baseline or 'N/A'} hace 3 años, cambio {cambio_no2})
- SO₂: {so2_actual or 'N/A'} µmol/m²
- CH₄: {ch4_actual or 'N/A'} ppb

DATOS DE SUPERFICIE (OpenAQ):
{pm25_texto}

CONTEXTO POBLACIONAL (radio 5km del centro del hexágono):
- Población estimada: {poblacion:,}
- Escuelas: {len(escuelas)}{_formatear_escuelas(escuelas)}
- Hospitales y clínicas: {len(hospitales)}
- Áreas protegidas o sitios Ramsar: {areas_texto}

PROYECTOS INDUSTRIALES CERCANOS (MIA-R SEMARNAT):
{_formatear_proyectos(proyectos)}

CONTEXTO ADICIONAL DE LA ZONA:
{descripcion_zona}

Escribe el reporte siguiendo la estructura del system prompt. Sé específico con los \
números. No inventes datos que no están en este input."""


# ============================================================
# Llamada a Claude
# ============================================================

async def generar_reporte(
    zona_nombre: str,
    estado: str,
    h3_index: str,
    lat: float,
    lon: float,
    indice: IndiceResultado,
    no2_actual: float | None,
    no2_baseline: float | None,
    so2_actual: float | None = None,
    ch4_actual: float | None = None,
    pm25_data: dict | None = None,
    poblacion: int = 0,
    escuelas: list[dict] | None = None,
    hospitales: list[dict] | None = None,
    areas_protegidas: list[str] | None = None,
    proyectos: list[dict] | None = None,
    descripcion_zona: str = "",
    modelo: str = "claude-sonnet-4-6",
) -> dict[str, Any]:
    """
    Genera un reporte llamando a Claude.

    Devuelve dict con:
    - contenido_md: el reporte en markdown
    - tokens_input, tokens_output: para tracking de costo
    - modelo_usado
    """
    client = get_client()

    user_prompt = construir_user_prompt(
        zona_nombre=zona_nombre,
        estado=estado,
        h3_index=h3_index,
        lat=lat,
        lon=lon,
        indice=indice,
        no2_actual=no2_actual,
        no2_baseline=no2_baseline,
        so2_actual=so2_actual,
        ch4_actual=ch4_actual,
        pm25_data=pm25_data,
        poblacion=poblacion,
        escuelas=escuelas or [],
        hospitales=hospitales or [],
        areas_protegidas=areas_protegidas or [],
        proyectos=proyectos or [],
        descripcion_zona=descripcion_zona,
    )

    response = client.messages.create(
        model=modelo,
        max_tokens=2000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_prompt}],
    )

    contenido = response.content[0].text

    return {
        'contenido_md': contenido,
        'tokens_input': response.usage.input_tokens,
        'tokens_output': response.usage.output_tokens,
        'modelo_usado': modelo,
    }
