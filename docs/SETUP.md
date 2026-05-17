# Setup inicial — primeros 30 minutos (TODOS)

Estos pasos los hace cada miembro del equipo en paralelo. Apenas terminen, arrancan sus bloques de trabajo.

## 1. Cuenta de Google Earth Engine (CRÍTICO — háganlo PRIMERO)

Earth Engine puede tardar minutos a horas en aprobar la cuenta. Es el único bloqueante con latencia humana.

1. Ir a https://earthengine.google.com/
2. Click "Get Started" / "Sign Up"
3. Usar cuenta Google personal (no corporativa si pueden evitarlo)
4. Para "intended use" poner: *"Hackathon project monitoring industrial pollution near vulnerable communities in Latin America"*
5. Crear un Google Cloud Project asociado (la UI te guía)
6. Anotar el `PROJECT_ID` — lo necesitarán todos

**Solo necesitan que UNA persona del equipo tenga cuenta Earth Engine aprobada.** Esa persona genera un service account JSON y lo comparte por gestor de secretos.

## 2. Supabase

1. Crear cuenta en https://supabase.com (con GitHub)
2. New project → región `us-east-1` o `sa-east-1`
3. Anotar:
   - `SUPABASE_URL`
   - `SUPABASE_ANON_KEY`
   - `SUPABASE_SERVICE_ROLE_KEY` (¡secreto!)
   - Database password
4. En SQL Editor, ejecutar:
   ```sql
   CREATE EXTENSION IF NOT EXISTS postgis;
   CREATE EXTENSION IF NOT EXISTS postgis_topology;
   ```
5. Cargar el esquema (ver `backend/sql/schema.sql`)

## 3. Repo en GitHub

```bash
gh repo create airelibre-latam --public --clone
cd airelibre-latam
mkdir -p docs backend frontend data-pipeline prompts
echo "node_modules\n.env\n.env.local\n*.pyc\n__pycache__\n.venv\n.next" > .gitignore
git add . && git commit -m "init" && git push
```

Invitar a todos como collaborators. Habilitar branch protection en `main`.

## 4. Claude Code en cada máquina

Cada miembro instala Claude Code:

```bash
# Cada uno con su Claude Pro
curl -fsSL https://claude.ai/install.sh | sh
claude login
```

Verificar que funciona:
```bash
cd airelibre-latam
claude
> "Lee el README.md y dime qué entiendes del proyecto"
```

## 5. Context7 MCP en Claude Code

Tienen Context7 Pro — úsenlo para que Claude no invente APIs de Earth Engine, MapLibre, etc.

```bash
# En cada máquina, agregar Context7 al config de Claude Code
claude mcp add context7 https://mcp.context7.com/mcp
```

## 6. Variables de entorno (compartir por 1Password / Bitwarden / Doppler)

Crear archivo `.env.example` en root del repo:

```bash
# Supabase
SUPABASE_URL=
SUPABASE_ANON_KEY=
SUPABASE_SERVICE_ROLE_KEY=
DATABASE_URL=

# Earth Engine
GEE_SERVICE_ACCOUNT_JSON=  # path al JSON o el JSON completo
GEE_PROJECT_ID=

# Claude API (los $20 de crédito)
ANTHROPIC_API_KEY=

# OpenRouter (backup)
OPENROUTER_API_KEY=

# Telegram bot
TELEGRAM_BOT_TOKEN=

# OpenAQ (no requiere key pero se puede registrar para mejores límites)
OPENAQ_API_KEY=
```

## 7. Cuentas de hosting (gratis)

- **Vercel:** signup con GitHub, import del repo (deploy a un dominio temporal desde ya)
- **Railway o Render:** signup con GitHub, conectar repo (todavía no deploy backend, solo cuenta lista)

## 8. Bot de Telegram (5 minutos)

1. Abrir Telegram, hablar con `@BotFather`
2. `/newbot` → nombre `AireLibreBot` o similar
3. Guardar el token en `.env`
4. Crear canal público `@AireLibreLATAM` para feed de alertas

## 9. Verificación final

Antes de arrancar los bloques de trabajo, confirmar que:

- [ ] Earth Engine aprobado (al menos 1 persona)
- [ ] Supabase project con PostGIS habilitado
- [ ] Repo en GitHub con todos como collaborators
- [ ] Claude Code funcionando en cada máquina
- [ ] Context7 MCP configurado
- [ ] `.env` compartido y poblado
- [ ] Bot de Telegram creado
- [ ] Vercel y Railway con cuenta

Si algo falla, **no avancen sin resolverlo** — multiplica problemas después.

## Comunicación durante el hackathon

- Canal de Discord/Slack del equipo abierto todo el tiempo
- Stand-up cada 4 horas (5 min cada uno: qué hice, qué bloquea, qué sigue)
- Cualquier decisión de arquitectura se anuncia en el canal antes de implementar
