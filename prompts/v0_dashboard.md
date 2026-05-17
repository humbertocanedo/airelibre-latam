# Prompt para v0.dev — Dashboard AireLibre

## Cómo usarlo

1. Ir a https://v0.dev
2. Pegar el prompt completo de abajo
3. Iterar 2-3 veces ajustando detalles
4. Click "Add to Codebase" o copiar el código a `frontend/`
5. Conectar al backend real después

## Prompt principal (pegar tal cual)

```
Build a dashboard for "AireLibre LATAM", an environmental monitoring platform for Latin America.

The dashboard must show industrial pollution risk for vulnerable communities. The interface is in Spanish.

Layout:
- Top bar: logo "AireLibre" with leaf icon, navigation links "Mapa", "Alertas", "Zonas", "Acerca de", and a "Generar reporte" CTA button on the right.
- Main content: split view with a large interactive map on the left (70% width) and a side panel on the right (30% width).
- Map area: full-height map placeholder (will be MapLibre GL). Floating legend in bottom-left showing risk categories: Bajo (green), Moderado (yellow), Alto (orange), Crítico (red). Floating zone selector in top-left as a dropdown with options "Topolobampo, Sinaloa", "Tula, Hidalgo", "Coatzacoalcos, Veracruz".
- Side panel default state (no hexagon selected): show a welcome card "Selecciona un hexágono en el mapa" with explanation, plus a list of "Alertas recientes" (3-4 mock items with severity badges).
- Side panel selected state: show hexagon ID at top, large risk score (0-100) with category badge, four progress bars for the components (Carga contaminante, Tendencia, Vulnerabilidad, Presión industrial), a small line chart placeholder for "Evolución NO₂ últimos 12 meses", a list of "Proyectos industriales cercanos" with 2-3 mock items, and a prominent "Generar reporte con IA" button at the bottom.
- Bottom strip across full width: small horizontal scroll of recent reports as cards, each with title, zone, date, and "Leer" link.

Style:
- Clean, professional, NOT corporate-bland. Inspired by environmental NGO sites like Global Forest Watch and Climate TRACE.
- Color palette: dark forest green primary (#1a5f3f), warm earth tones for accents, white background with subtle warm gray (#f8f7f4) for panels.
- Typography: Inter for UI, optionally a serif (like Lora) for report titles to feel editorial.
- Use shadcn/ui components: Card, Badge, Button, Progress, Tabs, ScrollArea.
- Lucide icons throughout: Leaf, MapPin, AlertTriangle, FileText, TrendingUp, Users, Factory, Sparkles (for the AI button).
- Subtle hover states. Skeleton loaders for the data sections.
- Mobile responsive: on small screens, side panel becomes a bottom drawer.

The risk score visualization in the panel must feel like a real instrument: large number (5xl font), category badge in matching color, with a brief context sentence below ("13 escuelas y 2 hospitales en radio de 5km").

Mock data realistic for Topolobampo, Sinaloa: hexagon near Bahía Santa María Ramsar site, NO₂ values, mention "Planta de amoniaco verde - Transition Industries" as a nearby project.

Make the "Generar reporte con IA" button visually distinctive — gradient or glow, with sparkles icon.
```

## Iteraciones sugeridas después del primer resultado

Si el primer output está genérico o feo, prueba:

```
Make it less SaaS-generic. Look at globalforestwatch.org and climatetrace.org for inspiration. The map should feel like the hero, not a feature. Reduce visual weight of UI chrome. Make the data feel important.
```

```
The map placeholder needs to take more visual weight. The risk legend and zone selector should be glassy/translucent overlays, not solid cards. Inspired by Apple Maps and Mapbox demos.
```

```
The side panel feels too dashboard-y. Make it feel more editorial — like reading a serious report. Use generous whitespace. Reports section at bottom should feel like a "newsroom feed".
```

## Después de v0

Cuando tengas el código de v0:

1. Bajar como zip o "Add to Codebase"
2. Mover componentes a `frontend/components/`
3. Crear archivo `frontend/app/page.tsx` que los use
4. Reemplazar mock data con fetch al backend
5. El componente del mapa se reemplaza por uno real con MapLibre + deck.gl (ver `frontend/components/Map.tsx`)
