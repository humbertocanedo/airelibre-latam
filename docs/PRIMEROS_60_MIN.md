# Primeros 60 minutos — checklist de ejecución

> Lee esto, ciérralo, y ejecuta. No vuelvas a abrirlo hasta el minuto 60.
> Si algo no aparece aquí, NO lo hagas en esta hora.

---

## Minuto 0-5: Earth Engine (PRIMERO, todo lo demás puede esperar)

- [ ] Abrir https://earthengine.google.com en una pestaña.
- [ ] Click "Get Started" / "Sign Up".
- [ ] Usar tu cuenta Google personal (no corporativa).
- [ ] En "Intended use" pegar:
  > *Hackathon project monitoring industrial pollution near vulnerable communities in Latin America. Personal/academic use, non-commercial.*
- [ ] Crear nuevo Google Cloud Project asociado. Anotar `PROJECT_ID` en una nota.
- [ ] Cerrar pestaña. **No volver hasta tener notificación de aprobación.** Sigue con todo lo demás.

---

## Minuto 5-15: Supabase

- [ ] Abrir https://supabase.com → New project.
- [ ] Nombre: `airelibre-latam`. Región: `us-east-1`. Password fuerte.
- [ ] Esperar 2 min a que aprovisione.
- [ ] **Anotar en nota local:**
  - `SUPABASE_URL`
  - `SUPABASE_ANON_KEY`
  - `SUPABASE_SERVICE_ROLE_KEY`
  - `DATABASE_URL` (formato: `postgresql://postgres:[PASSWORD]@db.xxxxx.supabase.co:5432/postgres`)
- [ ] SQL Editor → pegar el contenido completo de `backend/sql/schema.sql` → Run.
- [ ] Verificar: `SELECT id, nombre FROM zonas;` debe devolver 3 filas (topolobampo, tula, coatzacoalcos).

**Si falla "extension postgis does not exist":**
```sql
-- En SQL Editor primero
CREATE EXTENSION postgis;
-- Después correr el resto del schema.
```

---

## Minuto 15-25: Repo + entorno local

```bash
# Crear repo (necesitas gh CLI o hacerlo desde GitHub.com)
gh repo create airelibre-latam --public --clone
cd airelibre-latam

# Pegar contenido del zip airelibre-setup.zip
# (descomprimir y mover archivos al repo)

# .gitignore
cat > .gitignore <<EOF
node_modules/
__pycache__/
.env
.env.local
*.pyc
.venv
.next
data/
notebooks/.ipynb_checkpoints/
EOF

# Primer commit
git add .
git commit -m "init: setup desde plan de hackathon"
git push
```

---

## Minuto 25-35: Variables de entorno

- [ ] Crear `.env` en root del repo (NO commitear, ya está en .gitignore).
- [ ] Llenar con tus credenciales reales:

```bash
# Supabase
SUPABASE_URL=https://xxxxx.supabase.co
SUPABASE_ANON_KEY=eyJ...
SUPABASE_SERVICE_ROLE_KEY=eyJ...
DATABASE_URL=postgresql://postgres:PASSWORD@db.xxxxx.supabase.co:5432/postgres

# Earth Engine (vacío hasta que apruebe)
GEE_SERVICE_ACCOUNT_JSON=
GEE_PROJECT_ID=tu-project-id-anotado

# Claude API
ANTHROPIC_API_KEY=sk-ant-api...

# Telegram (opcional, lo creas después)
TELEGRAM_BOT_TOKEN=

# App
PORT=8000
NEXT_PUBLIC_API_URL=http://localhost:8000
```

- [ ] Frontend env: crear `frontend/.env.local`:
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_MAPLIBRE_STYLE=https://basemaps.cartocdn.com/gl/positron-gl-style/style.json
```

---

## Minuto 35-45: Claude Code + Context7

```bash
# Instalar Claude Code (verificar comando vigente en docs.claude.com)
npm install -g @anthropic-ai/claude-code

# Login con tu Claude Pro/Max
claude login

# Verificar
claude --version

# Configurar Context7 MCP
claude mcp add context7 https://mcp.context7.com/mcp

# Verificar
claude mcp list
```

**Smoke test:**
```bash
cd airelibre-latam
claude
> "Lee README.md y dime en una oración qué es este proyecto."
```

Si responde algo razonable, está funcionando. Salir con `/exit`.

---

## Minuto 45-55: Cuentas listas + bot Telegram

### Vercel
- [ ] https://vercel.com → Sign up con GitHub.
- [ ] Import del repo `airelibre-latam`.
- [ ] **Root directory:** `frontend`. Framework: Next.js.
- [ ] Deploy fallará porque no hay package.json todavía. **Está bien.** Solo queremos la cuenta vinculada al repo.

### Bot Telegram (5 min, opcional pero útil)
- [ ] Telegram → buscar `@BotFather` → `/newbot`.
- [ ] Nombre: `AireLibre Bot`. Username: `airelibre_latam_bot` (o variación).
- [ ] Anotar token en `.env`.
- [ ] Crear canal público `@AireLibreLATAM` (opcional, hazlo después si te sobra tiempo).

---

## Minuto 55-60: Decisión de Bloque 1

**Verificar:**
- [ ] ¿Earth Engine aprobado? Revisar email o dashboard.

### Si SÍ está aprobado:
- [ ] Crear service account JSON en Google Cloud Console:
  - IAM → Service Accounts → Create.
  - Roles: `Earth Engine Resource Viewer`.
  - Create key → JSON → descargar.
- [ ] Guardar el JSON en `~/.gee/service-account.json` (fuera del repo).
- [ ] Actualizar `.env`:
  ```
  GEE_SERVICE_ACCOUNT_JSON=/Users/tu-usuario/.gee/service-account.json
  ```
- [ ] **Plan A activo.** Ir a `PLAN_24H.md` Bloque 1 — Plan A.

### Si NO está aprobado:
- [ ] **Plan B activo.** Ir a `PLAN_24H.md` Bloque 1 — Plan B.
- [ ] Mientras esperas la aprobación (puede caer durante el bloque 2 o 3), trabajas con datos sintéticos o de fallback. Cuando llegue, swap los datos.

---

## ¿Qué NO hacer en esta hora?

Cosas que **van a tentarte** pero que NO debes hacer:

❌ Configurar Railway. (Lo haces en H18, no antes.)
❌ Empezar a leer documentación de deck.gl o MapLibre. (Para eso está Context7 MCP, lo activa Claude Code cuando lo necesite.)
❌ Hacer un primer commit "perfecto" reorganizando archivos. (Funciona como está. No toques.)
❌ Probar el cálculo del índice manualmente. (Ya está testeado, deja a Claude Code conectarlo.)
❌ Pensar en el deck del pitch. (H21, no antes.)
❌ Verificar que el código Python compila. (Ya lo verifiqué yo. Si rompe, lo arreglas en su bloque.)

---

## Estado al minuto 60 (checklist final)

- [ ] Earth Engine pidiendo aprobación (estado anotado).
- [ ] Supabase con esquema cargado, 3 zonas insertadas.
- [ ] Repo en GitHub con código inicial.
- [ ] `.env` y `frontend/.env.local` con credenciales reales.
- [ ] Claude Code instalado y respondiendo.
- [ ] Context7 MCP activo.
- [ ] Cuenta Vercel vinculada al repo.
- [ ] Bot Telegram con token (opcional).
- [ ] Decisión Plan A vs Plan B tomada.

**Si tienes 8/9 ✅, estás listo. Pasa a Bloque 1.**

**Si tienes <6/9, identifica el bloqueo, escala con Claude Code, y NO avances a Bloque 1 hasta resolver.** Un bloqueo en H1 multiplica problemas en H10.

---

## Última cosa antes de Bloque 1

- [ ] Apaga notificaciones del teléfono.
- [ ] Cierra Slack/Discord/correo personales.
- [ ] Llena botella de agua, ten snacks a mano.
- [ ] Música instrumental sin letra (recomendación: lofi, ambient, soundtracks).
- [ ] Pomodoro 50/10 (50 min foco, 10 min pausa) para los próximos 8 bloques.

Estás listo. Ve a `PLAN_24H.md` Bloque 1.
