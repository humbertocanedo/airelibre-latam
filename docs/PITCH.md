# Guión Pitch — AireLibre LATAM (3 minutos)

> **Versión 2:** Actualizada con datos verificados de Topolobampo (mayo 2026).
> El ángulo principal cambió: ahora la historia central es **Pacífico Mexinol**, cuya construcción arrancó el 23 de abril de 2026 — dos semanas antes del hackathon. Esto vuelve el pitch radicalmente más oportuno.

## Estructura

| Tiempo | Sección | Objetivo |
|--------|---------|----------|
| 0:00-0:20 | Hook | Captar atención emocional |
| 0:20-0:40 | Problema | Establecer el gap concreto |
| 0:40-1:55 | Demo | Mostrar el producto funcionando |
| 1:55-2:25 | Arquitectura e impacto | Demostrar viabilidad técnica |
| 2:25-2:50 | Diferenciación | Por qué AireLibre y no otro |
| 2:50-3:00 | Cierre | Call to action |

---

## Guión palabra por palabra

### 0:00 — Hook (20 seg)

> *(Imagen en pantalla: foto del sitio Ramsar Bahía de Ohuira con manglares y aves)*
>
> "Esto es el sitio Ramsar Lagunas de Santa María-Topolobampo-Ohuira. 22,500 hectáreas. El noveno humedal más importante de México. Aquí anidan 239 especies de aves migratorias y aquí nacen las larvas de camarón que sostienen a las comunidades pesqueras Mayo-Yoreme.
>
> Hace dos semanas — el 23 de abril — empezó la construcción de la planta de metanol más grande del mundo, justo aquí. Inversión: 3,300 millones de dólares. Y nadie está midiendo qué pasa con el aire."

### 0:20 — Problema (20 seg)

> "Los datos existen. Sentinel-5P de la Agencia Espacial Europea mide óxidos de nitrógeno y metano sobre cualquier punto del planeta todos los días. SEMARNAT publica los proyectos industriales aprobados. INEGI tiene mapeada cada escuela y cada hospital. **Pero nadie cruza estos datos para las comunidades que respiran ese aire.** Hasta hoy."

### 0:40 — Demo (75 seg)

> *(Compartir pantalla con AireLibre abierto en Topolobampo)*
>
> "AireLibre cruza esos datos. Esto es Topolobampo, Sinaloa. *(zoom)* Cada hexágono representa unos 5 kilómetros, coloreado por su índice de riesgo ambiental compuesto. *(click en hexágono crítico cerca de Ohuira)*
>
> Aquí mismo: Sentinel-5P muestra elevación de metano coincidente con el corredor industrial. Hay 8 escuelas y 2 hospitales en radio de 5 kilómetros. Está dentro del polígono del sitio Ramsar. Y cargamos los proyectos registrados en SEMARNAT: la planta de amoniaco de GPO — 2,200 toneladas diarias, denunciada por 11 relatores de la ONU en noviembre pasado por violaciones a derechos humanos del pueblo Mayo-Yoreme. Y la planta de metanol Pacífico Mexinol, que arrancó construcción hace dos semanas.
>
> *(click en 'Generar reporte con IA')*
>
> Claude API genera un reporte público en español accesible, con los datos, la metodología y las limitaciones explícitas. *(scroll del reporte)* Aquí no hay alarmismo, no hay propaganda — es lo que muestran los datos públicos cuando alguien por fin los cruza.
>
> *(volver al mapa)* Cualquier periodista, líder comunitario o regulador puede usar esto. Y como Mexinol apenas arrancó construcción, **AireLibre establece la línea base hoy** — para que dentro de 3 años, cuando empiece a operar, sepamos qué cambió de verdad."

### 1:55 — Arquitectura e impacto (30 seg)

> "Bajo el capó: Google Earth Engine procesa los terabytes de imágenes satelitales sin que descarguemos un solo pixel. Postgres con PostGIS y H3 guarda los hexágonos. FastAPI sirve la API pública. Claude Sonnet 4.6 genera la narrativa en español neutro de Latinoamérica. Todo construido en 24 horas con stack 100% open data y open source.
>
> Lo escalamos a cualquier zona de LATAM con dos líneas de configuración. Lo que hoy es Topolobampo, mañana es Tula, Coatzacoalcos, la minería ilegal en la Amazonía, o las refinerías de Cartagena."

### 2:25 — Diferenciación (25 seg)

> "Hay apps de calidad del aire. Hay dashboards de deforestación. **Lo que no había es una herramienta que cruce emisiones satelitales con permisos industriales y comunidades vulnerables, y exponga la combinación al público en lenguaje accesible y en español.**
>
> No competimos con SEMARNAT — la complementamos. No reemplazamos al periodismo — lo armamos con datos. No diagnosticamos enfermedades — disparamos las preguntas correctas a quienes sí pueden investigarlas."

### 2:50 — Cierre (10 seg)

> "AireLibre es open source. La URL está en pantalla. Los datos no son míos, son de las comunidades que respiran ese aire. Gracias."

---

## Cifras clave para memorizar (las 7 que sí o sí salen en el pitch)

1. **22,500 hectáreas** — sitio Ramsar
2. **239 especies** de aves
3. **9°** humedal más prioritario de México
4. **8 escuelas y 2 hospitales** en radio 5km del corredor industrial
5. **2,200 t/día** de amoniaco GPO
6. **USD 3,300 millones** Mexinol
7. **11 relatores ONU** noviembre 2025

---

## Preparación física

- **Velocidad:** ~150 palabras por minuto. El guión está calibrado.
- **Pausas:** después de "Hasta hoy" y después de "hace dos semanas". Que respiren.
- **Énfasis:** las palabras en **negrita** se acentúan.
- **Ojos:** mirar a jueces durante hook y cierre. Pantalla solo durante demo.

## Backups por si falla algo en vivo

1. **Si internet falla:** video pre-grabado de 60 seg listo en pestaña separada.
2. **Si Claude API tarda:** reporte previamente generado abierto en otra pestaña.
3. **Si el mapa no carga:** screenshot de pantalla completa abierto.

## Preguntas hostiles anticipadas

**"¿No es esto solo otra app de calidad del aire?"**
> "Las apps de calidad del aire muestran un número. AireLibre cruza ese número con los proyectos que generan ese aire, las comunidades que lo respiran, y los ecosistemas que lo absorben. La diferencia es que nuestro output dispara investigación, no solo informa."

**"¿Cómo evitan falsos positivos? Sentinel-5P tiene resolución gruesa."**
> "Tres formas: la resolución de 7 kilómetros es perfecta para nuestro nivel H3 regional, no pretendemos detectar puntos. Documentamos limitaciones explícitamente en cada reporte. Y cruzamos con OpenAQ en superficie cuando hay sensores cercanos. No es diagnóstico, es señal para investigar."

**"¿Cómo escalan a otros países?"**
> "El stack es genérico. Cambiamos polígono de zonas, conectamos al equivalente de SEMARNAT — CONAF en Chile, MMA en Brasil, MAATE en Ecuador — y al censo nacional. La lógica del índice y el frontend no cambian."

**"¿Las empresas pueden demandarlos?"**
> "Solo publicamos datos oficiales — Sentinel-5P es de la ESA, MIA-R es de SEMARNAT, INEGI es público. Los reportes de Claude usan lenguaje cuidadoso, no afirman causalidad sin evidencia. Tenemos disclaimer explícito de que no es diagnóstico oficial. La defensa legal está anticipada desde el diseño."

**"¿Por qué Topolobampo y no otra zona?"**
> "Tres razones: caso urgente (construcción de Mexinol arrancó hace dos semanas), evidencia de daño documentada por relatores de la ONU, y ecosistema único — sitio Ramsar, Patrimonio UNESCO. Pero el mismo sistema funciona en Tula, Coatzacoalcos o cualquier zona industrial de LATAM."

**"¿Cuál es el modelo de sostenibilidad?"**
> "Open source, datos abiertos, donaciones de fundaciones ambientales y journalism grants tipo Pulitzer Center o Mongabay. No monetizamos a comunidades vulnerables. Si algún día hay revenue, viene de licenciar el dataset agregado a investigación, no de paywall a las comunidades."

## Ensayos

- **Ensayo 1 (cronometrado):** primera lectura completa, posiblemente excedas 3 min. Recortar.
- **Ensayo 2 (con video grabado):** revisar postura, pausas, contacto visual.
- **Ensayo 3 (con preguntas hostiles aleatorias):** que alguien te dispare 3-4 preguntas tipo y respondas en menos de 30 seg cada una.
- **Antes del pitch:** descanso. NO ensayar más, llegas acartonado.
