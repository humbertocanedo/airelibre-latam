# AireLibre LATAM — Pre-clock Setup Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Llegar al H0 del hackathon con backend y frontend levantando localmente, repo público en GitHub con licencia MIT, todas las credenciales en `.env`, Claude Code + Context7 MCP funcionando, y rúbrica del hackathon leída para cerrar los 2 pendientes del spec.

**Architecture:** Tareas operativas secuenciales adaptadas a Windows/PowerShell. Orden por dependencia: Supabase primero (otros pasos requieren DATABASE_URL), repo segundo (Vercel requiere repo conectado), credenciales tercero, herramientas cuarto, smoke test al final, confirmaciones de rúbrica al inicio del Bloque 0.

**Tech Stack:** Supabase (Postgres + PostGIS), GitHub + gh CLI, Vercel, Anthropic API, Telegram Bot API, Claude Code CLI, Context7 MCP, Node 20+, Python 3.11+. Entorno: Windows 11 + PowerShell + Bash disponible.

**Estado inicial asumido:** Google Cloud Project creado, Earth Engine ya solicitado, llamada con compañera completada con resultados documentados en el spec.

---

## File Structure

Archivos locales que se crean o modifican en esta fase (todo dentro de `C:\Users\Humbe\HackLatam\`):

- **Crear:** `.gitignore` (raíz, si no existe ya con contenido suficiente)
- **Crear:** `.env` (raíz, gitignored, con credenciales reales)
- **Crear:** `frontend/.env.local` (gitignored, vars de cliente Next)
- **Crear:** `LICENSE` (raíz, MIT)
- **Crear:** `docs/superpowers/notes/2026-05-16-rubrica-confirmaciones.md` (1 archivo corto con resultados de leer la rúbrica)
- **No tocar:** todo lo demás del setup ya descomprimido (backend/, frontend/, data-pipeline/, prompts/, docs/, CLAUDE.md, README.md, HANDOFF.md, PROTOCOLO_TURNOS.md, EMPEZAR_AQUI.md, `.env.example`)

Recursos externos que se crean: proyecto Supabase, repo GitHub, key Anthropic, app Vercel vinculada, bot Telegram (opcional).

---

## Task 1: Crear proyecto Supabase y cargar schema

**Files:**
- Read: `backend/sql/schema.sql` (existente, ~10 KB)
- External: nuevo proyecto Supabase llamado `airelibre-latam`

- [ ] **Step 1: Abrir Supabase y crear proyecto nuevo**

Abre https://supabase.com en navegador. Si no tienes cuenta, sign up con GitHub. Click "New project" en el dashboard del org personal. Llena:
- Name: `airelibre-latam`
- Database password: genera una fuerte y **guárdala en gestor de contraseñas o nota local** (la vas a meter en `DATABASE_URL`)
- Region: `us-east-1` (más cerca de LATAM con baja latencia)
- Pricing plan: Free

Click "Create new project". Espera 2-3 min mientras aprovisiona.

- [ ] **Step 2: Copiar credenciales de Supabase**

En dashboard del proyecto → Settings (⚙) → API. Anota en nota local temporal (NO en el repo todavía):
- `SUPABASE_URL` (formato `https://xxxxxxxx.supabase.co`)
- `SUPABASE_ANON_KEY` (eyJ...)
- `SUPABASE_SERVICE_ROLE_KEY` (eyJ..., más larga)

Luego en Settings → Database → Connection string → URI → copiar y reemplazar `[YOUR-PASSWORD]` por el password real:
- `DATABASE_URL` (formato `postgresql://postgres.xxxxx:PASSWORD@aws-0-us-east-1.pooler.supabase.com:5432/postgres`)

- [ ] **Step 3: Habilitar extensión PostGIS y cargar schema**

En el dashboard del proyecto → SQL Editor → New query. Pegar primero:

```sql
CREATE EXTENSION IF NOT EXISTS postgis;
```

Click "Run". Debe responder "Success. No rows returned".

Luego nuevo query. Abrir `backend/sql/schema.sql` localmente, copiar TODO el contenido y pegarlo en el SQL Editor. Click "Run".

- [ ] **Step 4: Verificar que las 3 zonas se cargaron**

En SQL Editor, nuevo query:

```sql
SELECT id, nombre FROM zonas;
```

Run.
Expected: 3 filas — `topolobampo`, `tula`, `coatzacoalcos`. Si devuelve 0 filas o error, revisa que el schema haya ejecutado completo (el INSERT de zonas suele estar al final).

---

## Task 2: Inicializar git y crear repo público en GitHub

**Files:**
- Create: `.gitignore` (verificar/extender)
- Create: `LICENSE` (MIT)
- External: nuevo repo GitHub `airelibre-latam` público

- [ ] **Step 1: Verificar contenido de .gitignore**

En PowerShell:

```powershell
Test-Path C:\Users\Humbe\HackLatam\.gitignore
```

Si devuelve `False`, créalo con:

```powershell
@'
node_modules/
__pycache__/
.env
.env.local
*.pyc
.venv
.next
data/
notebooks/.ipynb_checkpoints/
airelibre-setup.zip
'@ | Out-File -Encoding utf8 C:\Users\Humbe\HackLatam\.gitignore
```

Si devuelve `True`, ábrelo y confirma que contiene al menos `.env`, `.env.local`, `node_modules/`, `__pycache__/`, `.next`. Si falta alguno, agrégalo.

- [ ] **Step 2: Crear LICENSE MIT**

```powershell
$year = 2026
$author = "Humberto"
@"
MIT License

Copyright (c) $year $author

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the ``"Software"``), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED ``"AS IS"``, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"@ | Out-File -Encoding utf8 C:\Users\Humbe\HackLatam\LICENSE
```

- [ ] **Step 3: Inicializar git y hacer primer commit local**

```powershell
git init
git add .gitignore LICENSE README.md CLAUDE.md EMPEZAR_AQUI.md HANDOFF.md PROTOCOLO_TURNOS.md .env.example backend frontend data-pipeline docs prompts
git status
```

Verifica que `git status` muestra los archivos staged pero **NO muestra `.env`, `.env.local`, ni el zip**. Si aparecen, revisa `.gitignore` antes de commitear.

Luego:

```powershell
git commit -m "init: setup desde plan de hackathon, MIT license"
```

Expected: commit creado, hash mostrado.

- [ ] **Step 4: Crear repo en GitHub y push**

Si tienes `gh` CLI:

```powershell
gh auth status
```

Si no estás logueado: `gh auth login` (sigue prompts, escoge GitHub.com → HTTPS → login con browser).

Luego crear el repo público y push:

```powershell
gh repo create airelibre-latam --public --source=. --remote=origin --push --description "Monitor independiente de polucion industrial sobre comunidades vulnerables en LATAM"
```

Si NO tienes `gh` CLI: ve a https://github.com/new → repo name `airelibre-latam` → Public → no inicializar con README (ya lo tienes) → Create → copia la URL HTTPS y ejecuta:

```powershell
git remote add origin https://github.com/<TU-USUARIO>/airelibre-latam.git
git branch -M main
git push -u origin main
```

- [ ] **Step 5: Verificar repo público accesible**

Abre en navegador `https://github.com/<TU-USUARIO>/airelibre-latam` en modo incógnito (para confirmar visibilidad pública). Debe cargar README.md visible y mostrar LICENSE como MIT en la barra lateral.

---

## Task 3: Crear .env raíz con credenciales reales

**Files:**
- Create: `.env` (raíz, gitignored)
- Read: `.env.example` (referencia)

- [ ] **Step 1: Copiar plantilla**

```powershell
Copy-Item C:\Users\Humbe\HackLatam\.env.example C:\Users\Humbe\HackLatam\.env
```

- [ ] **Step 2: Editar .env con credenciales reales**

Abre `C:\Users\Humbe\HackLatam\.env` en tu editor. Llena con los valores guardados en tareas anteriores y los que faltan:

```
# Supabase (Task 1)
SUPABASE_URL=https://xxxxxxxx.supabase.co
SUPABASE_ANON_KEY=eyJ...
SUPABASE_SERVICE_ROLE_KEY=eyJ...
DATABASE_URL=postgresql://postgres.xxxxx:PASSWORD@aws-0-us-east-1.pooler.supabase.com:5432/postgres

# Earth Engine (de tu Google Cloud Project, ya hecho)
GEE_SERVICE_ACCOUNT_JSON=
GEE_PROJECT_ID=tu-project-id

# Claude API (Task 4)
ANTHROPIC_API_KEY=

# Telegram (Task 6, opcional)
TELEGRAM_BOT_TOKEN=

# App
PORT=8000
NEXT_PUBLIC_API_URL=http://localhost:8000
```

`GEE_SERVICE_ACCOUNT_JSON` queda vacío hasta que Earth Engine apruebe y generes el service account JSON (se llena durante Bloque 0/1).
`ANTHROPIC_API_KEY` y `TELEGRAM_BOT_TOKEN` se llenan en las próximas tareas.

- [ ] **Step 3: Verificar que .env NO está tracked por git**

```powershell
git status
```

Expected: `.env` NO aparece en la lista. Si aparece, ABORTA y revisa `.gitignore` antes de seguir.

- [ ] **Step 4: Crear frontend/.env.local**

```powershell
@'
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_MAPLIBRE_STYLE=https://basemaps.cartocdn.com/gl/positron-gl-style/style.json
'@ | Out-File -Encoding utf8 C:\Users\Humbe\HackLatam\frontend\.env.local
```

- [ ] **Step 5: Verificar conteo mínimo de variables**

```powershell
(Get-Content C:\Users\Humbe\HackLatam\.env | Where-Object { $_ -match '^[A-Z]+=.+' }).Count
```

Expected: ≥ 6 (las que tienen valor real ahora; faltan ANTHROPIC y TELEGRAM que se llenan en tasks 4 y 6).

---

## Task 4: Crear Anthropic API key y validar saldo

**Files:**
- Modify: `C:\Users\Humbe\HackLatam\.env` (línea `ANTHROPIC_API_KEY=`)

- [ ] **Step 1: Crear API key en consola Anthropic**

Abre https://console.anthropic.com → Settings → API Keys → "Create Key". Nombre: `airelibre-hackathon`. Workspace: el que tenga los $20 de crédito disponibles.

Copia el valor `sk-ant-api03-...` UNA VEZ (no se vuelve a mostrar).

- [ ] **Step 2: Pegar en .env**

Abre `.env` y reemplaza `ANTHROPIC_API_KEY=` por `ANTHROPIC_API_KEY=sk-ant-api03-...`.

- [ ] **Step 3: Verificar saldo y key con curl**

En PowerShell:

```powershell
$env:ANTHROPIC_API_KEY = (Get-Content C:\Users\Humbe\HackLatam\.env | Select-String '^ANTHROPIC_API_KEY=(.+)$').Matches.Groups[1].Value
$headers = @{
  "x-api-key" = $env:ANTHROPIC_API_KEY
  "anthropic-version" = "2023-06-01"
  "content-type" = "application/json"
}
$body = @{
  model = "claude-sonnet-4-6"
  max_tokens = 32
  messages = @(@{ role = "user"; content = "Di 'AireLibre' y nada mas." })
} | ConvertTo-Json -Depth 5
Invoke-RestMethod -Uri "https://api.anthropic.com/v1/messages" -Method Post -Headers $headers -Body $body | ConvertTo-Json -Depth 5
```

Expected: respuesta con `content` que incluye la palabra `AireLibre`. Si error 401 → key inválida. Si error 429 → revisa rate limits o saldo.

- [ ] **Step 4: Verificar dashboard de uso**

Abre https://console.anthropic.com → Usage. Confirma que aparece 1 request reciente y que el saldo restante es ~$20 (menos centavos del test).

---

## Task 5: Conectar Vercel al repo (sin desplegar todavía)

**Files:** ninguno local

- [ ] **Step 1: Iniciar sesión en Vercel**

Abre https://vercel.com. Si no tienes cuenta, sign up con GitHub (asegúrate de autorizar acceso al repo `airelibre-latam`).

- [ ] **Step 2: Importar el repo**

Dashboard → "Add New..." → "Project" → busca `airelibre-latam` → click "Import".

Configuración:
- **Framework Preset:** Next.js (autodetectado)
- **Root Directory:** click "Edit" → seleccionar `frontend`
- **Build Command:** default (`next build`)
- **Environment Variables:** agregar `NEXT_PUBLIC_API_URL=http://localhost:8000` (placeholder, se actualiza en Bloque 6 al deploy real del backend)

Click "Deploy". El deploy fallará porque `frontend/package.json` aún no tiene scripts completos ni dependencias instaladas en CI — **es esperado y aceptable**. Solo queremos el repo vinculado.

- [ ] **Step 3: Verificar vínculo**

En el dashboard de Vercel debe aparecer el proyecto `airelibre-latam` con badge "Failed" o similar. Está bien. Lo que importa es que existe y está conectado al repo.

---

## Task 6: Crear bot Telegram (opcional, ~5 min)

**Files:**
- Modify: `C:\Users\Humbe\HackLatam\.env` (línea `TELEGRAM_BOT_TOKEN=`)

Si vas con poco tiempo o decides cortar Telegram del alcance, **salta esta tarea entera**. No bloquea el resto.

- [ ] **Step 1: Crear bot con BotFather**

En Telegram, busca `@BotFather` → start → `/newbot`. Sigue prompts:
- Bot name: `AireLibre LATAM`
- Bot username: `airelibre_latam_bot` (o variación si está tomado, debe terminar en `_bot`)

BotFather responde con un token tipo `123456789:ABC-DEF1234ghIkl-zyx57W2v1u123ew11`.

- [ ] **Step 2: Pegar token en .env**

Abre `.env` y reemplaza `TELEGRAM_BOT_TOKEN=` por `TELEGRAM_BOT_TOKEN=<token>`.

- [ ] **Step 3: Test rápido**

```powershell
$token = (Get-Content C:\Users\Humbe\HackLatam\.env | Select-String '^TELEGRAM_BOT_TOKEN=(.+)$').Matches.Groups[1].Value
Invoke-RestMethod -Uri "https://api.telegram.org/bot$token/getMe"
```

Expected: JSON con `"ok": true` y `"username": "airelibre_latam_bot"`.

- [ ] **Step 4 (opcional): Crear canal público**

En Telegram → menú → New Channel → name `AireLibre LATAM` → username `AireLibreLATAM` (si disponible) → público. Agregar el bot como administrador del canal con permiso de publicar mensajes.

---

## Task 7: Instalar Claude Code + Context7 MCP

**Files:** ninguno en el repo

- [ ] **Step 1: Verificar Node 20+**

```powershell
node --version
```

Expected: `v20.x.x` o superior. Si menor: instalar Node 20 LTS desde https://nodejs.org antes de seguir.

- [ ] **Step 2: Instalar Claude Code globalmente**

```powershell
npm install -g @anthropic-ai/claude-code
```

Expected: instalación sin errores. Si hay permission denied en Windows, abre PowerShell como Admin y reintentar.

- [ ] **Step 3: Login**

```powershell
claude login
```

Sigue el flujo del browser para autenticar con tu cuenta Claude Max.

- [ ] **Step 4: Verificar versión**

```powershell
claude --version
```

Expected: número de versión (ej. `2.x.x`). Si comando no se encuentra, agrega el path de npm global al PATH y reabre PowerShell.

- [ ] **Step 5: Agregar Context7 MCP**

```powershell
claude mcp add context7 https://mcp.context7.com/mcp
claude mcp list
```

Expected: `context7` aparece en la lista de MCP servers conectados.

---

## Task 8: Smoke test pre-H0

**Files:** ninguno modificado

- [ ] **Step 1: Backend levanta**

En una terminal PowerShell nueva:

```powershell
cd C:\Users\Humbe\HackLatam\backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:DATABASE_URL = (Get-Content ..\.env | Select-String '^DATABASE_URL=(.+)$').Matches.Groups[1].Value
$env:ANTHROPIC_API_KEY = (Get-Content ..\.env | Select-String '^ANTHROPIC_API_KEY=(.+)$').Matches.Groups[1].Value
uvicorn main:app --reload
```

Expected: arranque sin errores fatales, log de Uvicorn en `http://127.0.0.1:8000`. Si error de import o de conexión a Supabase, anótalo en `HANDOFF.md` para resolver en Bloque 0 (no es bloqueante para terminar el setup; algunos errores del backend solo se resuelven al pasar Bloque 2).

- [ ] **Step 2: Health check**

En otra terminal:

```powershell
Invoke-RestMethod http://localhost:8000/health
```

Expected: respuesta JSON `{"status": "ok"}` o similar. Si 404: el endpoint `/health` puede no existir aún en `backend/main.py` y se implementa en Bloque 2 — está OK, no es bloqueante.

- [ ] **Step 3: Frontend instala dependencias**

En otra terminal:

```powershell
cd C:\Users\Humbe\HackLatam\frontend
npm install
```

Expected: instalación sin errores. Si `package.json` referencía paquetes que aún no existen en npm (Next 15 RC, deck.gl beta), revisa versiones y ajusta antes de continuar. Anota cualquier warning de seguridad pero no te frenes con ellos.

- [ ] **Step 4: Frontend levanta**

```powershell
npm run dev
```

Expected: Next.js arranca en `http://localhost:3000`. Abre en navegador. Es OK si la página es minimal — solo confirmas que el dev server corre.

- [ ] **Step 5: Claude Code smoke**

En otra terminal:

```powershell
cd C:\Users\Humbe\HackLatam
claude
```

Dentro de la sesión:

```
Lee README.md y dime en una oracion que es este proyecto.
```

Expected: Claude Code responde algo razonable que menciona AireLibre y polución industrial. Si falla autenticación: reintenta `claude login`. Salir con `/exit`.

- [ ] **Step 6: Detener servicios y commitear progreso**

En cada terminal con servicio corriendo: `Ctrl+C` para detener.

```powershell
cd C:\Users\Humbe\HackLatam
git add LICENSE .gitignore
git status
```

Verifica que solo aparecen `LICENSE`, `.gitignore` modificado, y nada de `.env` ni `node_modules`.

```powershell
git commit -m "chore: gitignore + MIT license"
git push
```

---

## Task 9: Leer rúbrica y cerrar pendientes del spec

**Files:**
- Create: `C:\Users\Humbe\HackLatam\docs\superpowers\notes\2026-05-16-rubrica-confirmaciones.md`
- Modify: `C:\Users\Humbe\HackLatam\docs\superpowers\specs\2026-05-16-airelibre-cierre-decisiones-design.md` (sección "Pendientes que se cierran al inicio del Bloque 0")

Esta tarea cierra los dos `TBD` que quedaron flagged en el spec. Hazla al inicio del Bloque 0 (justo cuando arranca el reloj), no antes (gastas energía leyendo la rúbrica dos veces).

- [ ] **Step 1: Releer rúbrica oficial con foco**

Abre la URL/PDF de la rúbrica oficial del hackathon. Toma notas específicas sobre:

1. **Documento escrito como entregable:**
   - ¿Es obligatorio o opcional?
   - ¿Longitud máxima (páginas o palabras)?
   - ¿Formato (PDF, markdown, Google Doc)?
   - ¿Estructura prescrita (problema/solución/etc) o formato libre?

2. **Plataforma de entrega del paquete:**
   - URL del formulario o plataforma.
   - Formato de subida (un archivo zip, links separados, ambos).
   - Deadline exacto en horario local (con TZ).
   - ¿Permite editar tras enviar?

- [ ] **Step 2: Documentar las respuestas**

Crear `docs/superpowers/notes/2026-05-16-rubrica-confirmaciones.md` con:

```markdown
# Confirmaciones de rúbrica (Bloque 0)

**Fecha:** 2026-05-16
**Fuente:** [URL de la rúbrica oficial]

## Documento escrito

- Obligatorio: [sí/no]
- Longitud máxima: [N páginas / N palabras]
- Formato: [PDF / Markdown / etc]
- Estructura: [prescrita con secciones X, Y, Z / libre]

## Plataforma de entrega

- URL: [link al formulario]
- Formato de subida: [zip / links separados / etc]
- Deadline: [YYYY-MM-DD HH:MM TZ]
- ¿Editable post-envío?: [sí/no]

## Otros criterios relevantes notados

- [cualquier cosa sorpresa que cambie el plan]
```

- [ ] **Step 3: Actualizar el spec con las respuestas**

Editar `docs/superpowers/specs/2026-05-16-airelibre-cierre-decisiones-design.md`, sección "Pendientes que se cierran al inicio del Bloque 0". Reemplazar los dos bullets de `[pendiente]` con los valores concretos. Ejemplo:

Antes:
```
- Confirmar formato exacto y longitud máxima del documento escrito según la rúbrica oficial del hackathon. Si la rúbrica difiere de lo asumido aquí (1-2 páginas formato libre), actualizar Bloque 6 antes de empezar.
```

Después (ajustado a lo que diga la rúbrica):
```
- Documento escrito CONFIRMADO: 2 páginas máx, PDF, formato libre. Bloque 6 sin cambios.
```

- [ ] **Step 4: Si la rúbrica cambia el plan, ajustar Bloque 6 inline**

Solo si las respuestas de rúbrica difieren significativamente de los supuestos del spec:

- Si documento > 3 páginas: mover trabajo del 6 al 7, ajustar Bloque 7 para incluir cierre más extenso.
- Si deadline es antes de H48 efectivo: re-mapear bloques hacia atrás.
- Si formato de entrega es complejo (formulario con 20 campos): reservar 30 min extra en Bloque 8.

- [ ] **Step 5: Commit confirmaciones**

```powershell
cd C:\Users\Humbe\HackLatam
git add docs/superpowers/notes/2026-05-16-rubrica-confirmaciones.md docs/superpowers/specs/2026-05-16-airelibre-cierre-decisiones-design.md
git commit -m "docs: cerrar pendientes de rubrica al inicio de Bloque 0"
git push
```

---

## Post-plan: cómo se conecta esto con PLAN_48H.md

Cuando termines este plan (Tasks 1-8 antes de H0 + Task 9 al inicio de Bloque 0), el siguiente artefacto a seguir es `docs/PLAN_48H.md` empezando por **Bloque 1 (H2-H8)**. Recordatorio de los ajustes ya cerrados en el spec:

- Bloques 0-4 quedan tal cual en `docs/PLAN_48H.md`.
- Bloques 5-8 siguen la versión reescrita en el spec `2026-05-16-airelibre-cierre-decisiones-design.md` (video como entregable principal en lugar de pitch en vivo).
- Plan B Earth Engine: datos sintéticos marcados como demo si no aprueba en H3-H4.
- Reparto de turnos: H0-H21 Humberto, H21-H42 compañera, H42-H48 Humberto.
- Llamada obligatoria de medio camino: H28.

Durante la ejecución del hackathon, `HANDOFF.md` es la fuente de verdad del estado actual del proyecto; este plan y el spec son artefactos de referencia ya cerrados.
