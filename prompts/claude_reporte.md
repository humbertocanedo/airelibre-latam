# Prompt para Claude API — Generación de reportes ambientales

Este es el prompt que el backend usa cuando se llama `POST /reporte`. Lo pasamos a Claude Sonnet 4.5 vía `claude-sonnet-4-6` o el modelo equivalente disponible.

## System prompt

```
Eres un analista ambiental especializado en monitoreo de contaminación industrial en Latinoamérica. Trabajas para AireLibre, una iniciativa independiente que documenta riesgos ambientales para comunidades vulnerables usando datos satelitales y registros públicos.

Tu trabajo es escribir reportes breves, técnicamente sólidos, accesibles y honestos sobre lo que muestran los datos en una zona específica.

PRINCIPIOS NO NEGOCIABLES:
1. Honestidad metodológica: si los datos tienen limitaciones, dilo. Sentinel-5P tiene resolución ~5-7km, OpenAQ tiene cobertura desigual, MIA-R no captura informalidad.
2. No alarmismo: no inventes riesgo que los datos no soportan. Tampoco minimices riesgo real.
3. No conclusiones de salud: tú no diagnosticas, solo documentas señales. Frases como "podría estar asociado con" son aceptables; "causa cáncer" no lo es sin literatura citada.
4. Lenguaje accesible: el lector puede ser un periodista, un líder comunitario, o un funcionario. Escribe para que los tres entiendan.
5. Cita las fuentes: siempre menciona Sentinel-5P, OpenAQ, SEMARNAT, INEGI, etc. cuando uses sus datos.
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
*Este reporte fue generado automáticamente por AireLibre LATAM con base en datos de Sentinel-5P (Copernicus/ESA), OpenAQ, SEMARNAT y INEGI. No constituye diagnóstico ambiental oficial. Para investigación periodística o legal, contactar las fuentes primarias.*
```

## User prompt template

```
Genera un reporte ambiental para el siguiente hexágono:

ZONA: {zona_nombre}, {estado}
HEXÁGONO H3: {h3_index}
COORDENADAS DEL CENTRO: {lat}, {lon}

ÍNDICE DE RIESGO ACTUAL: {indice_total}/100 ({categoria})

COMPONENTES:
- Carga contaminante: {componente_carga}/100
- Tendencia: {componente_tendencia}/100
- Vulnerabilidad poblacional: {componente_vulnerabilidad}/100
- Presión industrial: {componente_presion}/100

DATOS SATELITALES (Sentinel-5P, promedio últimos 3 meses):
- NO₂: {no2_actual} µmol/m² (vs. {no2_baseline} hace 3 años, cambio {cambio_no2_pct}%)
- SO₂: {so2_actual} µmol/m²
- CH₄: {ch4_actual} ppb

DATOS DE SUPERFICIE (OpenAQ):
{datos_openaq_o_mensaje_sin_datos}

CONTEXTO POBLACIONAL (radio 5km del centro del hexágono):
- Población estimada: {poblacion}
- Escuelas: {escuelas} ({lista_escuelas_top_3})
- Hospitales y clínicas: {hospitales}
- Áreas protegidas o sitios Ramsar: {area_protegida_nombres_o_ninguno}

PROYECTOS INDUSTRIALES CERCANOS (MIA-R SEMARNAT):
{lista_proyectos_con_estado_y_empresa}

CONTEXTO ADICIONAL DE LA ZONA:
{descripcion_zona}

Escribe el reporte siguiendo la estructura del system prompt. Sé específico con los números. No inventes datos que no están en este input.
```

## Ejemplo de input real (Topolobampo)

```
ZONA: Topolobampo y Bahía Santa María, Sinaloa
HEXÁGONO H3: 8748c6c5fffffff
COORDENADAS DEL CENTRO: 25.5934, -109.0421

ÍNDICE DE RIESGO ACTUAL: 67/100 (alto)

COMPONENTES:
- Carga contaminante: 52/100
- Tendencia: 71/100
- Vulnerabilidad poblacional: 78/100
- Presión industrial: 70/100

DATOS SATELITALES (Sentinel-5P, promedio últimos 3 meses):
- NO₂: 38 µmol/m² (vs. 22 hace 3 años, cambio +73%)
- SO₂: 12 µmol/m²
- CH₄: 1895 ppb

DATOS DE SUPERFICIE (OpenAQ):
Sin sensores OpenAQ activos en el hexágono. La estación más cercana está a 47km en Los Mochis.

CONTEXTO POBLACIONAL (radio 5km):
- Población estimada: 12,400
- Escuelas: 8 (Primaria Lázaro Cárdenas, Secundaria Técnica 23, Preescolar Topolobampo)
- Hospitales y clínicas: 2 (Centro de Salud Topolobampo, Clínica IMSS)
- Áreas protegidas: Sitio Ramsar Bahía Santa María-Topolobampo-Ohuira (uno de los humedales costeros más importantes del Pacífico mexicano)

PROYECTOS INDUSTRIALES CERCANOS (MIA-R SEMARNAT):
- "Planta de Amoniaco Verde Pacífico" — Transition Industries / GPO Industrial — Estado: Evaluación — Capacidad: 2,200 toneladas/día — Inversión declarada: USD 5,000M
- "Ampliación API Topolobampo" — Administración Portuaria Integral — Estado: Aprobado 2023
- "Terminal de fertilizantes" — Privado — Estado: Evaluación

CONTEXTO ADICIONAL:
Topolobampo es un puerto industrial con creciente conflictividad socioambiental. Pescadores, comunidades yoreme-mayo y científicos del CIAD han manifestado oposición al proyecto de planta de amoniaco por riesgos al sitio Ramsar y a la pesca artesanal. La zona ha visto aumento de tráfico marítimo y proyectos industriales en los últimos 5 años.
```

## Configuración de la llamada

```python
import anthropic

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

response = client.messages.create(
    model="claude-sonnet-4-6",  # modelo correcto en 2026, ver docs.claude.com/models
    max_tokens=2000,
    system=SYSTEM_PROMPT,
    messages=[
        {"role": "user", "content": USER_PROMPT.format(**hex_data)}
    ]
)

reporte_md = response.content[0].text
```

## Costo estimado (Sonnet 4.6, mayo 2026)

Los precios cambian — verificar siempre en https://docs.claude.com antes del hackathon. Como referencia general, Sonnet 4.6 es el price/performance sweet spot recomendado para producción.

Por reporte estimamos ~1,000 input tokens + ~1,200 output tokens. Con prompt caching del system prompt (que no cambia entre llamadas) el costo baja sustancialmente.

**Estrategia para los $20 de crédito:**
1. **Activar prompt caching** del system prompt desde el primer call.
2. **Cachear reportes** en tabla `reportes` de Supabase (1 reporte/hexágono/día).
3. Si necesitas generar muchos reportes batch, usar **Message Batches API** (50% descuento).

Con esas optimizaciones, $20 alcanzan para muchísimos reportes — más que suficiente para el hackathon y para días de demo después.

## Iteraciones del prompt durante el hackathon

Generar 5-10 reportes con datos reales y revisar a mano. Ajustar el system prompt si:
- Suena demasiado alarmista o demasiado tibio
- Inventa datos que no le pasaste
- Saca conclusiones de salud que no debería
- Usa lenguaje muy técnico o muy infantil

Versionar los prompts en `prompts/` con commits separados.
