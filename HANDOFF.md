# HANDOFF — Estado del proyecto entre turnos

> Este documento se ACTUALIZA cada vez que alguien suelta el teclado.
> Quien entra al turno lo LEE antes de tocar nada.
> Si está desactualizado, NO se trabaja hasta que el que sale lo complete.

---

## Última actualización

**Quién salió:** [nombre]
**Fecha y hora:** [YYYY-MM-DD HH:MM]
**Bloque actual:** [B0/B1/B2/...]
**Próximo turno entra:** [nombre o "cualquiera"]

---

## Estado actual del proyecto

### ¿Qué está funcionando?

- [ ] Setup inicial (Earth Engine, Supabase, repo, .env)
- [ ] Pipeline de datos Sentinel-5P → Supabase
- [ ] Backend FastAPI local (puerto 8000)
- [ ] Endpoint `/health`
- [ ] Endpoint `/zonas`
- [ ] Endpoint `/zonas/{id}/hexagonos`
- [ ] Endpoint `/hexagonos/{h3}` (detalle)
- [ ] Endpoint `/hexagonos/{h3}/reporte` (genera reporte con Claude)
- [ ] Frontend Next.js local (puerto 3000)
- [ ] Mapa MapLibre con hexágonos visibles
- [ ] Panel lateral con info del hexágono
- [ ] Generación de reportes en vivo
- [ ] Topolobampo con datos reales
- [ ] Tula como segunda zona
- [ ] Bot de Telegram
- [ ] Deploy frontend (Vercel)
- [ ] Deploy backend (Railway)
- [ ] Mobile responsive

### ¿Qué está roto o a medias?

[Descripción específica. Ej: "El endpoint /hexagonos/{h3}/reporte funciona pero
a veces tarda 12 segundos. Probable causa: prompt caching no está implementado
todavía. Issue conocido, no es bug crítico."]

### ¿Qué decisiones quedaron tomadas?

[Lista de decisiones importantes que el otro debe respetar. Ej:
- "Decidimos usar `claude-sonnet-4-6`, NO Opus. No cambiar."
- "Datos sintéticos marcados como demo en reporte. Plan B activo, EE no llegó."
- "Cortamos bot de Telegram, vamos atrasados."]

---

## Cómo arrancar el entorno

### Backend
```bash
cd backend
source .venv/bin/activate    # o tu equivalente
uvicorn main:app --reload
# Debe responder en http://localhost:8000/health
```

### Frontend
```bash
cd frontend
npm run dev
# Debe abrir en http://localhost:3000
```

### Verificar que todo está conectado

```bash
# Backend respondiendo
curl http://localhost:8000/health

# Una zona con sus hexágonos
curl http://localhost:8000/zonas/topolobampo/hexagonos | jq '.features | length'
# Debería devolver un número (cantidad de hexágonos)
```

---

## Próximo paso concreto

[Acción específica que debe hacer quien entra. Ej: "Implementar prompt caching
del system prompt en services/claude.py. Ver prompts/claude_reporte.md sección
'prompt caching'. Probar que el costo del segundo reporte baja en el dashboard
de Anthropic."]

---

## Sesión activa de Claude Code

- **¿Hay sesión abierta?** [sí/no]
- **¿Qué tarea le estaba pidiendo?** [resumen breve]
- **¿Quedó esperando respuesta del humano?** [sí/no]
- **Si no quieres continuar esa sesión, ciérrala con /exit antes de empezar otra**

---

## Bugs conocidos (no críticos)

[Lista de issues que sabemos pero no son bloqueantes. Ej:
- "Click en hexágono fuera de zona activa muestra error en consola, pero UI sigue funcionando"
- "Loading state del reporte desaparece muy rápido si está cacheado"]

---

## Cosas en las que NO toques

[Cosas frágiles que ya funcionan y no vale la pena tocar. Ej:
- "El cálculo del índice de riesgo en services/riesgo.py ya está testeado y
  funciona. No refactorizar."
- "El estilo del mapa con MapboxOverlay es delicado. Si lo tocas, prueba en
  navegador antes de commitear."]

---

## Commits importantes desde el último handoff

[Lista breve de commits que importan, no todos. Ej:
- `a3f9d2e` Implementé endpoint de reportes
- `bf8e1c4` Fix: CORS para localhost:3000
- `cd7a5f1` Frontend conectado a backend real]

---

## Hora estimada para próximo handoff

**¿Cuánto tiempo crees que durarás en este turno?** [N horas]
**Si excedes, ¿avisas o sigues?** [decisión personal pero comuníquenlo]

---

## Comentarios libres / dudas

[Cualquier cosa que el otro deba saber pero no encaje en las secciones anteriores.
Ej: "Probé varios estilos de reporte y el que mejor sonó fue el más corto. Si
generas más reportes, sigue ese tono." o "Earth Engine está rebotando con error
429 cada 10 queries, agreguemos un sleep si vuelven a llamarlo."]

---

## Para el que entra: checklist rápido

Antes de empezar a codear:

1. [ ] Leíste este documento completo (5 min).
2. [ ] Hiciste `git pull` para tener el código más reciente.
3. [ ] Levantaste backend y frontend localmente (5 min más).
4. [ ] Verificaste que el último commit funciona como espera.
5. [ ] Entendiste el "próximo paso concreto" arriba.
6. [ ] Si algo no te queda claro, escribes en el chat al que salió.

Si las 6 marcadas: arranca tu turno. Buena suerte. 🌿
