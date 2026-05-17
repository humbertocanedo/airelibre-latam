# Índice de Riesgo Ambiental — Definición técnica

Este documento define cómo se calcula el índice de riesgo por hexágono. Es el corazón intelectual del proyecto — debe ser **defendible ante un científico ambiental** pero **simple de implementar en 4 horas**.

## Principios

1. **Transparente:** cada componente tiene una fórmula clara, no es una caja negra.
2. **Justificable:** cada peso tiene una razón explicable a un comunero o periodista.
3. **Reproducible:** mismo input → mismo output.
4. **No alarmista:** no inventamos riesgo donde no hay datos; ausencia de datos no es ausencia de riesgo, pero tampoco es riesgo confirmado.

## Variables de entrada por hexágono H3

Para cada hexágono `h` calculamos:

| Variable | Fuente | Unidad |
|----------|--------|--------|
| `no2_actual` | Sentinel-5P, promedio últimos 3 meses | µmol/m² |
| `no2_baseline` | Sentinel-5P, promedio mismo periodo año X-3 | µmol/m² |
| `so2_actual` | Sentinel-5P, promedio últimos 3 meses | µmol/m² |
| `ch4_actual` | Sentinel-5P, promedio últimos 12 meses | ppb |
| `pm25_superficie` | OpenAQ, mediana últimos 3 meses (si hay sensor) | µg/m³ |
| `escuelas_5km` | DENUE INEGI, conteo en radio 5km del centroide | conteo |
| `hospitales_5km` | DENUE INEGI, conteo en radio 5km | conteo |
| `poblacion_5km` | INEGI Marco Geoestadístico | personas |
| `area_protegida_5km` | Protected Planet WDPA, intersección | bool |
| `proyectos_mia_5km` | SEMARNAT MIA-R, conteo en radio 5km | conteo |

## Componentes del índice

### Componente 1: Carga contaminante (0-100)

Normaliza emisiones contra umbrales de referencia OMS y promedios regionales.

```python
def carga_contaminante(no2, so2, pm25):
    # Umbrales referencia OMS / EPA (anuales)
    NO2_REF = 40   # µmol/m² aprox equivalente
    SO2_REF = 20
    PM25_REF = 5   # µg/m³ guía OMS 2021

    score_no2 = min(100, (no2 / NO2_REF) * 50)
    score_so2 = min(100, (so2 / SO2_REF) * 50)
    score_pm25 = min(100, (pm25 / PM25_REF) * 50) if pm25 else None

    # Si no hay PM2.5 superficie, peso solo en satelitales
    if score_pm25 is None:
        return 0.6 * score_no2 + 0.4 * score_so2
    return 0.4 * score_no2 + 0.3 * score_so2 + 0.3 * score_pm25
```

### Componente 2: Tendencia (0-100)

Detecta deterioro reciente vs. baseline histórico.

```python
def tendencia(no2_actual, no2_baseline):
    if no2_baseline == 0:
        return 50  # neutral si no hay baseline
    cambio_pct = ((no2_actual - no2_baseline) / no2_baseline) * 100
    # +50% en 3 años → score 100
    # 0% → score 50
    # -50% → score 0
    return max(0, min(100, 50 + cambio_pct))
```

### Componente 3: Vulnerabilidad poblacional (0-100)

Cuánta gente sensible está expuesta.

```python
def vulnerabilidad(escuelas, hospitales, poblacion, area_protegida):
    score = 0
    # Densidad poblacional (hasta 40 puntos)
    score += min(40, (poblacion / 10000) * 10)
    # Infraestructura sensible (hasta 40 puntos)
    score += min(20, escuelas * 4)
    score += min(20, hospitales * 5)
    # Área protegida cercana (20 puntos fijos)
    if area_protegida:
        score += 20
    return min(100, score)
```

### Componente 4: Presión industrial (0-100)

Cuántos proyectos industriales hay aprobados o en evaluación cerca.

```python
def presion_industrial(proyectos_mia):
    # 0 proyectos → 0
    # 1 proyecto → 30
    # 2 proyectos → 60
    # 3+ proyectos → 100
    return min(100, proyectos_mia * 30)
```

## Índice compuesto final

```python
def indice_riesgo(hex_data):
    c1 = carga_contaminante(hex_data.no2, hex_data.so2, hex_data.pm25)
    c2 = tendencia(hex_data.no2_actual, hex_data.no2_baseline)
    c3 = vulnerabilidad(
        hex_data.escuelas_5km,
        hex_data.hospitales_5km,
        hex_data.poblacion_5km,
        hex_data.area_protegida_5km
    )
    c4 = presion_industrial(hex_data.proyectos_mia_5km)

    # Pesos justificados:
    # - Carga (35%): es la realidad medible actual
    # - Tendencia (20%): deterioro es señal de alarma
    # - Vulnerabilidad (30%): gente expuesta importa
    # - Presión industrial (15%): riesgo prospectivo
    indice = 0.35*c1 + 0.20*c2 + 0.30*c3 + 0.15*c4

    return {
        'indice': round(indice, 1),
        'componentes': {
            'carga_contaminante': round(c1, 1),
            'tendencia': round(c2, 1),
            'vulnerabilidad': round(c3, 1),
            'presion_industrial': round(c4, 1)
        },
        'categoria': categorizar(indice)
    }

def categorizar(indice):
    if indice < 25: return 'bajo'
    if indice < 50: return 'moderado'
    if indice < 75: return 'alto'
    return 'crítico'
```

## Limitaciones explícitas (para honestidad intelectual)

Documentar abiertamente en la web:

1. **Sentinel-5P tiene resolución ~5-7km**, no detecta puntos de emisión específicos.
2. **PM2.5 superficie depende de OpenAQ**, que tiene cobertura desigual en LATAM.
3. **MIA-R no captura informalidad** — proyectos sin permiso no aparecen.
4. **No es un diagnóstico de salud** — es una señal para investigar más a fondo.
5. **Pesos son juicio del equipo**, no consensus científico — invitamos crítica y ajuste.

Esto **fortalece** el proyecto, no lo debilita. Los jueces premian honestidad metodológica.

## Validación rápida (si hay tiempo)

Comparar nuestro índice contra:
- Reportes de SEMARNAT sobre zonas de saturación atmosférica
- Listados de Top 10 ciudades más contaminadas LATAM (IQAir)
- Casos públicos de conflictos socioambientales (CEMDA, OCMAL)

Si Topolobampo, Tula y Coatzacoalcos salen alto → señal de que el índice tiene sentido.
