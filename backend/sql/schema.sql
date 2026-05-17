-- AireLibre LATAM - Esquema inicial Supabase
-- Ejecutar en SQL Editor de Supabase después de habilitar PostGIS

-- =========================================
-- Extensiones
-- =========================================
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS postgis_topology;
CREATE EXTENSION IF NOT EXISTS h3 CASCADE;  -- si está disponible
-- Si h3 no está disponible en Supabase, usamos h3-py en el backend
-- y guardamos h3_index como TEXT (15 chars hex)

-- =========================================
-- Tabla: zonas (las áreas piloto)
-- =========================================
CREATE TABLE IF NOT EXISTS zonas (
    id              TEXT PRIMARY KEY,  -- 'topolobampo', 'tula', 'coatzacoalcos'
    nombre          TEXT NOT NULL,
    estado          TEXT NOT NULL,
    pais            TEXT DEFAULT 'México',
    descripcion     TEXT,
    geometria       GEOMETRY(Polygon, 4326) NOT NULL,
    centro_lat      DOUBLE PRECISION NOT NULL,
    centro_lon      DOUBLE PRECISION NOT NULL,
    creado_en       TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_zonas_geom ON zonas USING GIST (geometria);

-- =========================================
-- Tabla: hexagonos (grilla H3 nivel 7 sobre cada zona)
-- =========================================
CREATE TABLE IF NOT EXISTS hexagonos (
    h3_index        TEXT PRIMARY KEY,  -- ej '872830829ffffff'
    zona_id         TEXT NOT NULL REFERENCES zonas(id),
    geometria       GEOMETRY(Polygon, 4326) NOT NULL,
    centro_lat      DOUBLE PRECISION NOT NULL,
    centro_lon      DOUBLE PRECISION NOT NULL,
    poblacion       INTEGER DEFAULT 0,
    escuelas_5km    INTEGER DEFAULT 0,
    hospitales_5km  INTEGER DEFAULT 0,
    area_protegida  BOOLEAN DEFAULT FALSE,
    proyectos_mia   INTEGER DEFAULT 0,
    actualizado_en  TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_hex_geom ON hexagonos USING GIST (geometria);
CREATE INDEX idx_hex_zona ON hexagonos (zona_id);

-- =========================================
-- Tabla: mediciones (series temporales de contaminantes)
-- =========================================
CREATE TABLE IF NOT EXISTS mediciones (
    id              BIGSERIAL PRIMARY KEY,
    h3_index        TEXT NOT NULL REFERENCES hexagonos(h3_index),
    fecha           DATE NOT NULL,
    contaminante    TEXT NOT NULL,  -- 'no2', 'so2', 'ch4', 'co', 'pm25', 'pm10'
    valor           DOUBLE PRECISION NOT NULL,
    unidad          TEXT NOT NULL,
    fuente          TEXT NOT NULL,  -- 'sentinel5p', 'openaq', 'firms'
    metadata        JSONB,
    UNIQUE(h3_index, fecha, contaminante, fuente)
);

CREATE INDEX idx_med_h3_fecha ON mediciones (h3_index, fecha DESC);
CREATE INDEX idx_med_contaminante ON mediciones (contaminante);

-- =========================================
-- Tabla: indices_riesgo (snapshot del índice por hexágono)
-- =========================================
CREATE TABLE IF NOT EXISTS indices_riesgo (
    id                      BIGSERIAL PRIMARY KEY,
    h3_index                TEXT NOT NULL REFERENCES hexagonos(h3_index),
    calculado_en            TIMESTAMPTZ DEFAULT NOW(),
    indice_total            DOUBLE PRECISION NOT NULL,
    categoria               TEXT NOT NULL,  -- 'bajo', 'moderado', 'alto', 'crítico'
    componente_carga        DOUBLE PRECISION,
    componente_tendencia    DOUBLE PRECISION,
    componente_vulnerabilidad DOUBLE PRECISION,
    componente_presion      DOUBLE PRECISION,
    valores_brutos          JSONB  -- snapshot de variables usadas
);

CREATE INDEX idx_riesgo_h3 ON indices_riesgo (h3_index, calculado_en DESC);
CREATE INDEX idx_riesgo_categoria ON indices_riesgo (categoria);

-- =========================================
-- Tabla: proyectos_industriales (de MIA-R SEMARNAT)
-- =========================================
CREATE TABLE IF NOT EXISTS proyectos_industriales (
    id              TEXT PRIMARY KEY,  -- clave MIA si existe
    nombre          TEXT NOT NULL,
    empresa         TEXT,
    sector          TEXT,
    estado_proyecto TEXT,  -- 'aprobado', 'evaluacion', 'rechazado'
    fecha_ingreso   DATE,
    fecha_resolucion DATE,
    geometria       GEOMETRY(Point, 4326),
    municipio       TEXT,
    estado          TEXT,
    descripcion     TEXT,
    enlace_oficial  TEXT,
    fuente          TEXT DEFAULT 'SEMARNAT-MIA-R',
    metadata        JSONB
);

CREATE INDEX idx_proyectos_geom ON proyectos_industriales USING GIST (geometria);
CREATE INDEX idx_proyectos_estado ON proyectos_industriales (estado_proyecto);

-- =========================================
-- Tabla: comunidades (escuelas, hospitales, comunidades)
-- =========================================
CREATE TABLE IF NOT EXISTS puntos_sensibles (
    id              BIGSERIAL PRIMARY KEY,
    nombre          TEXT NOT NULL,
    tipo            TEXT NOT NULL,  -- 'escuela', 'hospital', 'comunidad', 'area_protegida'
    geometria       GEOMETRY(Point, 4326) NOT NULL,
    metadata        JSONB
);

CREATE INDEX idx_puntos_geom ON puntos_sensibles USING GIST (geometria);
CREATE INDEX idx_puntos_tipo ON puntos_sensibles (tipo);

-- =========================================
-- Tabla: reportes (cache de reportes generados por Claude)
-- =========================================
CREATE TABLE IF NOT EXISTS reportes (
    id              BIGSERIAL PRIMARY KEY,
    h3_index        TEXT REFERENCES hexagonos(h3_index),
    zona_id         TEXT REFERENCES zonas(id),
    tipo            TEXT NOT NULL,  -- 'hexagono', 'zona', 'alerta'
    titulo          TEXT NOT NULL,
    contenido_md    TEXT NOT NULL,
    indice_snapshot DOUBLE PRECISION,
    publico         BOOLEAN DEFAULT TRUE,
    creado_en       TIMESTAMPTZ DEFAULT NOW(),
    metadata        JSONB
);

CREATE INDEX idx_reportes_h3 ON reportes (h3_index, creado_en DESC);
CREATE INDEX idx_reportes_zona ON reportes (zona_id, creado_en DESC);

-- =========================================
-- Tabla: alertas (eventos significativos)
-- =========================================
CREATE TABLE IF NOT EXISTS alertas (
    id              BIGSERIAL PRIMARY KEY,
    h3_index        TEXT REFERENCES hexagonos(h3_index),
    zona_id         TEXT REFERENCES zonas(id),
    tipo            TEXT NOT NULL,  -- 'umbral_superado', 'nuevo_proyecto', 'tendencia_critica'
    severidad       TEXT NOT NULL,  -- 'info', 'media', 'alta', 'critica'
    titulo          TEXT NOT NULL,
    descripcion     TEXT,
    creado_en       TIMESTAMPTZ DEFAULT NOW(),
    publicado_en    TIMESTAMPTZ,  -- cuando se publicó al canal
    reporte_id      BIGINT REFERENCES reportes(id),
    metadata        JSONB
);

CREATE INDEX idx_alertas_creado ON alertas (creado_en DESC);
CREATE INDEX idx_alertas_severidad ON alertas (severidad);

-- =========================================
-- Tabla: suscripciones_telegram
-- =========================================
CREATE TABLE IF NOT EXISTS suscripciones_telegram (
    chat_id         BIGINT PRIMARY KEY,
    zona_id         TEXT REFERENCES zonas(id),
    severidad_min   TEXT DEFAULT 'media',
    creado_en       TIMESTAMPTZ DEFAULT NOW()
);

-- =========================================
-- Datos iniciales: zonas piloto
-- =========================================
INSERT INTO zonas (id, nombre, estado, descripcion, centro_lat, centro_lon, geometria) VALUES
(
    'topolobampo',
    'Topolobampo y Bahía Santa María',
    'Sinaloa',
    'Puerto industrial y sitio Ramsar amenazado por proyecto de planta de amoniaco',
    25.6011, -109.0517,
    ST_GeomFromText('POLYGON((-109.30 25.40, -108.85 25.40, -108.85 25.80, -109.30 25.80, -109.30 25.40))', 4326)
),
(
    'tula',
    'Tula de Allende',
    'Hidalgo',
    'Refinería PEMEX, termoeléctrica CFE y cementeras — zona de saturación atmosférica reconocida',
    20.0533, -99.3408,
    ST_GeomFromText('POLYGON((-99.55 19.85, -99.15 19.85, -99.15 20.25, -99.55 20.25, -99.55 19.85))', 4326)
),
(
    'coatzacoalcos',
    'Corredor Coatzacoalcos-Minatitlán',
    'Veracruz',
    'Complejo petroquímico histórico con conflictos socioambientales recurrentes',
    18.1346, -94.4585,
    ST_GeomFromText('POLYGON((-94.65 17.95, -94.25 17.95, -94.25 18.35, -94.65 18.35, -94.65 17.95))', 4326)
)
ON CONFLICT (id) DO NOTHING;

-- =========================================
-- Vista útil: último índice por hexágono
-- =========================================
CREATE OR REPLACE VIEW v_riesgo_actual AS
SELECT DISTINCT ON (h.h3_index)
    h.h3_index,
    h.zona_id,
    h.geometria,
    h.centro_lat,
    h.centro_lon,
    r.indice_total,
    r.categoria,
    r.componente_carga,
    r.componente_tendencia,
    r.componente_vulnerabilidad,
    r.componente_presion,
    r.calculado_en
FROM hexagonos h
LEFT JOIN indices_riesgo r ON r.h3_index = h.h3_index
ORDER BY h.h3_index, r.calculado_en DESC;

-- =========================================
-- Row Level Security (lectura pública, escritura solo service_role)
-- =========================================
ALTER TABLE zonas ENABLE ROW LEVEL SECURITY;
ALTER TABLE hexagonos ENABLE ROW LEVEL SECURITY;
ALTER TABLE mediciones ENABLE ROW LEVEL SECURITY;
ALTER TABLE indices_riesgo ENABLE ROW LEVEL SECURITY;
ALTER TABLE proyectos_industriales ENABLE ROW LEVEL SECURITY;
ALTER TABLE puntos_sensibles ENABLE ROW LEVEL SECURITY;
ALTER TABLE reportes ENABLE ROW LEVEL SECURITY;
ALTER TABLE alertas ENABLE ROW LEVEL SECURITY;

CREATE POLICY "lectura publica zonas" ON zonas FOR SELECT USING (true);
CREATE POLICY "lectura publica hexagonos" ON hexagonos FOR SELECT USING (true);
CREATE POLICY "lectura publica mediciones" ON mediciones FOR SELECT USING (true);
CREATE POLICY "lectura publica indices" ON indices_riesgo FOR SELECT USING (true);
CREATE POLICY "lectura publica proyectos" ON proyectos_industriales FOR SELECT USING (true);
CREATE POLICY "lectura publica puntos" ON puntos_sensibles FOR SELECT USING (true);
CREATE POLICY "lectura publica reportes" ON reportes FOR SELECT USING (publico = true);
CREATE POLICY "lectura publica alertas" ON alertas FOR SELECT USING (true);
