# PROTOCOLO DE TURNOS — Cómo trabajar dos en uno

> Léanlo los dos al inicio. No es decoración — son reglas que evitan que se sabote en mutuo el proyecto.

---

## La regla de oro

**Una persona codea a la vez.** No hay coordinación en tiempo real durante el trabajo. Se relevan cuando uno no puede seguir, no se ayudan mutuamente al mismo tiempo.

Por qué: dos personas codeando en paralelo crean conflictos de merge, decisiones encontradas, y duplicación de trabajo. En 48h con interrupciones, eso es muerte.

---

## Las 5 reglas innegociables

### 1. Antes de empezar tu turno

- Lee `HANDOFF.md` completo (5 min).
- Haz `git pull` siempre.
- Levanta el entorno local y verifica que funciona como dejó el otro.
- Si algo no funciona como esperabas, mensaje al que salió antes de tocar nada.

### 2. Mientras codeas

- Commits cada hora mínimo. Mensaje claro: `bloque-3: panel lateral con detalle de hexágono`.
- Push al menos cada 2 horas.
- Si encuentras un bug del otro, NO lo arregles en silencio. Marca en `HANDOFF.md` y avisa.
- Si tomas una decisión arquitectónica importante, documenta el "por qué" en el commit message o en `HANDOFF.md`.

### 3. Antes de soltar el teclado

Obligatorio, en este orden:

```bash
# 1. Verifica que todo lo que rompiste, lo dejaste arreglado o documentado
# 2. Commit y push
git add -A
git commit -m "bloque-X: descripción de lo hecho"
git push

# 3. Actualiza HANDOFF.md
# 4. Avisa por chat: "Salgo del turno, handoff actualizado"
```

**No salgas sin esos 4 pasos.** Si te urgió salir, avisa que el handoff está sin actualizar y vuelves en 10 min a actualizarlo.

### 4. Cuando encuentres conflicto

Si abres el proyecto y el código del otro te parece mal hecho:

- **Primer instinto: NO lo reescribas.** El otro probablemente tenía contexto que tú no ves.
- **Segundo instinto: pregunta.** Mensaje en chat: "Vi que hiciste X en archivo Y, ¿por qué?"
- **Tercer instinto: si después de hablar siguen sin acuerdo, sigue el plan.** Quien tomó la decisión primero, manda.

### 5. Sobre Claude Code

Cuando entras a tu turno y el otro dejó sesión activa de Claude Code:

- Si la conversación está pidiéndote algo al humano: léela y respóndele al hilo del otro.
- Si está en medio de generar código: déjala terminar antes de pedir algo nuevo.
- Si ya no aplica lo que pedía: `/exit` y arrancas sesión nueva con contexto fresco.

**No mezclen tareas en una sola sesión de Claude Code.** Una sesión por bloque o por tarea grande. Si Claude Code se confunde, pierdes 30 minutos en aclarar.

---

## Cómo se ven los turnos típicos

### Turno corto (1-2h)

Si vas a estar disponible 1-2 horas:

- Toma una tarea acotada del bloque actual.
- No empieces una tarea grande que no puedas terminar.
- Si la tarea es "implementar endpoint", está bien.
- Si la tarea es "rediseñar backend", no.

### Turno largo (3-5h)

- Toma un bloque completo o medio bloque.
- Marca checkpoint cada hora (commit + nota mental).
- Si te quedas atorado 30 min en algo, escribe en chat preguntando al otro. Sigues con otra tarea mientras te responde.

### Turno de relevo de emergencia (1h)

Cuando el otro avisa "no doy más, releva 1h":

- Lee handoff rápido (3 min).
- Identifica qué quedó a medias y termínalo (no empieces nuevo).
- Si no hay nada a medias, ataca el siguiente paso concreto.
- Marca commit al final aunque sea pequeño.

---

## Comunicación entre turnos

### Canal de chat (WhatsApp/Signal/Telegram)

**Para qué SÍ:**
- "Entro al turno"
- "Salgo del turno, handoff actualizado"
- "Encontré bug X, lo dejé documentado, ¿lo arreglas tú o yo después?"
- "Atorado con esto: [error], cualquier idea?"
- "Cambié de approach en frontend, ver commit `abc123`"

**Para qué NO:**
- Discutir arquitectura larga
- Pegar bloques de código
- Pelear por decisiones tomadas
- Pedir feedback en tiempo real

Para esas cosas, comentarios en commits o sección "Comentarios libres" del HANDOFF.

### Llamada de voz

Solo en momentos críticos:
- Decisión de "cortamos feature X" o "seguimos"
- Estrategia para el pitch
- Cuando el plan B se activa y hay que reasignar

Mínimo viable: 1 llamada al cierre del Bloque 4 (medio del proyecto) para alinear sobre el último tramo.

---

## Pelea común y cómo evitarla

### "Yo lo habría hecho diferente"

Cuando entres y veas que el otro tomó una decisión que tú no habrías tomado:

- Si funciona: déjala. La perfección no gana hackathons.
- Si no funciona pero no es bloqueante: déjala, marca como bug conocido.
- Si no funciona y es bloqueante: arregla, comunica en commit message.

**No reescribas por gusto.** Solo por necesidad.

### "Tomó la decisión sin consultarme"

Cuando trabajan en turnos secuenciales y uno toma una decisión arquitectónica:

- Es válido. Quien está activo decide.
- Si discrepas: comentas en chat, pero respetas hasta el siguiente turno.
- Si es realmente grave: llamada de voz para alinear.

**Importante:** documentar la decisión en el commit message ayuda mucho al otro a entender por qué.

### "Me toca lo más aburrido"

Reparto natural según fuerza personal. Pero si sienten que el otro se quedó con todo lo bonito:

- Llamada corta. "Necesito hacer X porque me motiva más".
- Ajusten asignación restante.
- No acumulen frustración.

---

## Mantra del equipo

> "Acabamos a tiempo y orgullosos, juntos, con menos features pero mejor demo, antes que con más features pero mal demo."

Esa frase resuelve la mayoría de las discusiones. Si una decisión va contra eso, no se hace.

---

## Cuando uno colapsa

Es probable que en algún momento uno de los dos se desespere, se enoje, o se rinda. Es normal en hackathons largos.

**Si tú colapsas:**
- Avisa por chat: "Necesito 30 min de pausa". No desaparezcas en silencio.
- Sal de la casa, camina, come, duerme.
- Cuando vuelvas: handoff actualizado del otro y arrancas fresco.

**Si la otra persona colapsa:**
- No la presiones.
- Toma el turno aunque no te toque.
- Cuando vuelva, sin reproches. El hackathon importa, pero la relación importa más.

---

## Para el pitch

Decidan al inicio (NO al final):

- ¿Quién presenta en vivo? Probablemente quien tenga más facilidad de hablar.
- ¿La otra persona está disponible durante el pitch para soporte técnico (compartir pantalla, mostrar URL, etc)?
- ¿Si hay Q&A después, responde uno o ambos?

Documentar en `docs/PITCH.md` la decisión.

---

## Última nota

Dos personas en turnos puede ser más productivo que dos personas en paralelo, **si confían el uno en el otro** y **siguen el protocolo**.

Si en algún momento el protocolo está estorbando más que ayudando: cambien el protocolo. No el plan, no la calidad — el protocolo.

Suerte. 🌿
