# 🚀 EMPEZAR AQUÍ — AireLibre LATAM

> Hackathon de 48 horas, dos personas, turnos secuenciales en la misma máquina.
> Una persona codea a la vez con Claude Code. Relevo cuando el activo no puede continuar.

---

## Quién debe leer qué

### Tú (que arrancas primero)

1. **`PROTOCOLO_TURNOS.md`** — reglas de cómo trabajar dos en uno (10 min)
2. **`docs/PRIMEROS_60_MIN.md`** — ejecuta el setup minuto a minuto (5 min lectura, 60 ejecución)
3. **`docs/PLAN_48H.md`** — vista completa de los 8 bloques (10 min)
4. **`docs/CASO_TOPOLOBAMPO.md`** — memoriza las 7 cifras clave (5 min)

### Tu compañera (cuando entre por primera vez)

1. **`PROTOCOLO_TURNOS.md`** — reglas (10 min)
2. **`HANDOFF.md`** — qué dejaste tú (5 min)
3. **`docs/PLAN_48H.md`** — entender en qué bloque está (5 min)
4. **`CLAUDE.md`** — opcional, ayuda si quiere usar Claude para refinar plan

### Cada relevo posterior

Solo **`HANDOFF.md`** (5 min) + revisar el bloque actual de `docs/PLAN_48H.md`.

---

## Lo que tienes ya armado

```
airelibre/
├── EMPEZAR_AQUI.md                         ← este archivo
├── CLAUDE.md                               ← contexto para Claude (brainstorm)
├── HANDOFF.md                              ← se actualiza en cada relevo
├── PROTOCOLO_TURNOS.md                     ← reglas para trabajar dos en uno
│
├── docs/
│   ├── PRIMEROS_60_MIN.md                  ← checklist setup paso a paso
│   ├── PLAN_48H.md                         ← plan completo de 8 bloques
│   ├── CASO_TOPOLOBAMPO.md                 ← caso ancla VERIFICADO con fuentes
│   ├── PITCH.md                            ← guión 3 min con cifras y backups
│   ├── INDICE_RIESGO.md                    ← definición técnica del índice
│   └── SETUP.md                            ← referencia general
│
├── prompts/
│   ├── claude_code_arranque.md             ← prompts iniciales por bloque
│   ├── claude_reporte.md                   ← prompt para Claude API
│   └── v0_dashboard.md                     ← prompt para v0.dev
│
├── backend/                                ← FastAPI + Claude + Supabase
├── data-pipeline/                          ← Earth Engine + H3
├── frontend/                               ← Next.js + MapLibre + deck.gl
└── .env.example                            ← variables que necesitas
```

---

## Resumen del plan

**Tiempo:** ~27 horas-persona efectivas en 48h calendario.
**Caso ancla:** Topolobampo, Sinaloa (Pacífico Mexinol arrancó construcción el 23 abril 2026).
**Zonas:** Topolobampo principal + Tula como segunda zona (si da tiempo).
**Stack:** Next.js 15 + MapLibre + deck.gl + FastAPI + Supabase + Earth Engine + Claude Sonnet 4.6.

### Los 8 bloques

| Bloque | H | Foco |
|--------|---|------|
| 0 | H0-H2 | Setup + Earth Engine pidiendo aprobación |
| 1 | H2-H8 | Pipeline de datos Sentinel-5P |
| 2 | H8-H14 | Backend FastAPI + Claude API |
| 3 | H14-H20 | Frontend con datos mock |
| 4 | H20-H28 | Conexión real + Tula como zona 2 |
| 5 | H28-H36 | Pulido + Telegram + video |
| 6 | H36-H42 | Deploy + mobile + deck |
| 7 | H42-H46 | Ensayo de pitch |
| 8 | H46-H48 | Buffer + pitch |

---

## Antes de empezar — checklist crítico

Tú debes confirmar antes de arrancar el reloj:

- [ ] Leíste `PROTOCOLO_TURNOS.md`.
- [ ] Tu compañera leyó `PROTOCOLO_TURNOS.md`.
- [ ] Definieron canal de comunicación entre turnos (WhatsApp/Signal/Telegram).
- [ ] Definieron quién presenta en vivo el pitch.
- [ ] Ambos tienen acceso al repo de GitHub.
- [ ] Ambos saben dónde está la cuenta de Claude Max (en tu máquina, sesión iniciada).
- [ ] `.env` con credenciales está poblado y accesible.

Si las 7 marcadas: arranca con `docs/PRIMEROS_60_MIN.md`.

---

## Las 3 cosas que SÍ haces tú a mano (no delegas a Claude Code)

1. **Iterar el system prompt de Claude API** (`prompts/claude_reporte.md`).
   Lees reportes generados, ajustas tono, regeneras. Producto puro.

2. **Probar el demo end-to-end como si fueras juez.**
   En H28-H30, ojos frescos, anotas lo feo. Claude Code no puede hacer esto.

3. **Ensayar el pitch.**
   En H42, cronómetro en mano. Solo tú puedes pulir tu propia voz.

Todo lo demás se delega a Claude Code con prompts acotados.

---

## Reglas para sesiones con Claude Code

### Patrón base de un prompt bien hecho

```
Lee estos archivos: [lista corta].

Tarea: [descripción específica con archivo destino].

Antes de codear:
1. Plan en bullets.
2. Dudas que tengas.
3. Verifica con Context7 las APIs de [librería que cambia rápido].

Después de codear:
1. Muéstrame output/screenshot.
2. NO avances sin que confirme.
```

### Antipatrones a evitar

❌ "Construye toda la app" — sesión gigante, pierde contexto.
❌ "Haz lo que creas mejor" — sin restricciones, output basura.
❌ Aceptar plan sin leer — luego pierdes 1h debuggeando algo no aprobado.
❌ "Arregla todo" cuando algo falla — pega el error literal, pide arreglar SOLO eso.
❌ Reformular cuando no funciona — pega el error literal, no parafrasees.

### Cuando Claude Code se equivoca

```
Ese código no compila. Error literal:
[pega traceback completo]

Dame 3 hipótesis de la causa, ordenadas. Después arregla la más probable,
no toques otra cosa.
```

---

## Cifras que ambos memorizan (para el pitch)

1. **22,500 hectáreas** sitio Ramsar
2. **239 especies** de aves
3. **9°** humedal más prioritario de México
4. **2,200 t/día** amoniaco GPO
5. **USD 3,300 millones** Mexinol
6. **11 relatores ONU** (noviembre 2025)
7. **23 de abril de 2026** inicio Mexinol

---

## Lo que NO se corta nunca

- Mapa con hexágonos reales de Sentinel-5P sobre Topolobampo
- Al menos 1 reporte generado por Claude API
- Caso Topolobampo en pitch con cifras verificadas
- URL pública accesible
- Pitch de 3 minutos cronometrado

## Lo que se corta sin discutir si vas atrasado

(en orden, cortar primero al último)

1. Tula como zona 2 (queda solo Topolobampo)
2. Bot de Telegram
3. Deploy backend a Railway (queda con ngrok)
4. Mobile responsive completo
5. Animaciones secundarias

---

## Una última cosa

El proyecto no será perfecto. Será bueno. **Bueno gana hackathons.**

Tienen un plan claro, un caso ancla verificado, código base sólido, Claude como aliado, y se tienen el uno al otro.

Lo único que puede salir mal es perder tiempo en cosas que no importan, o pelearse por decisiones que no valen la pelea.

Respiren. Pongan música. Y vayan a `PRIMEROS_60_MIN.md`.

🌎🌿
