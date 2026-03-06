-- =====================================================
-- ESQUEMA INICIAL PARA API COMUNITARIA DOLORES HIDALGO
-- =====================================================

-- Crear extensión para UUID (opcional, para IDs más seguros)
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- =====================================================
-- TABLAS CATÁLOGO (independientes)
-- =====================================================

-- Comunidades donde viven los artesanos
CREATE TABLE comunidades (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    municipio VARCHAR(100) NOT NULL DEFAULT 'Dolores Hidalgo',
    descripcion TEXT,
    latitud DECIMAL(10, 8),
    longitud DECIMAL(11, 8),
    activo BOOLEAN DEFAULT true,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT comunidades_nombre_activo_unique UNIQUE (nombre, activo)
);

COMMENT ON TABLE comunidades IS 'Comunidades, ranchos y colonias de Dolores Hidalgo';
COMMENT ON COLUMN comunidades.nombre IS 'Nombre de la comunidad (ej: Rancho El Llanito)';
COMMENT ON COLUMN comunidades.municipio IS 'Siempre Dolores Hidalgo, pero flexible para expansión';

-- Oficios tradicionales
CREATE TABLE oficios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    descripcion TEXT,
    categoria VARCHAR(50),
    imagen_url TEXT,
    activo BOOLEAN DEFAULT true,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

COMMENT ON TABLE oficios IS 'Oficios y artesanías tradicionales de la región';

-- =====================================================
-- TABLA PRINCIPAL: ARTESANOS
-- =====================================================

CREATE TABLE artesanos (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellidos VARCHAR(100),
    email VARCHAR(200) UNIQUE,
    telefono VARCHAR(20),

    comunidad_id INTEGER REFERENCES comunidades(id) ON DELETE SET NULL,
    oficio_principal_id INTEGER REFERENCES oficios(id) ON DELETE SET NULL,

    años_experiencia INTEGER CHECK (años_experiencia >= 0 AND años_experiencia <= 100),
    biografia TEXT,
    frase_representativa VARCHAR(300),

    foto_url TEXT,
    foto_galeria TEXT[],
    sitio_web VARCHAR(200),
    facebook VARCHAR(100),
    instagram VARCHAR(100),
    whatsapp VARCHAR(20),

    taller_direccion VARCHAR(300),
    taller_latitud DECIMAL(10, 8),
    taller_longitud DECIMAL(11, 8),
    como_llegar TEXT,

    verificado BOOLEAN DEFAULT false,
    verificado_por INTEGER,
    fecha_verificacion TIMESTAMP,

    activo BOOLEAN DEFAULT true,
    destacado BOOLEAN DEFAULT false,
    visitas INTEGER DEFAULT 0,

    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ultima_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    registrado_por INTEGER
);

-- Índices para búsquedas frecuentes
CREATE INDEX idx_artesanos_comunidad ON artesanos(comunidad_id);
CREATE INDEX idx_artesanos_oficio ON artesanos(oficio_principal_id);
CREATE INDEX idx_artesanos_verificado ON artesanos(verificado);
CREATE INDEX idx_artesanos_destacado ON artesanos(destacado);
CREATE INDEX idx_artesanos_nombre ON artesanos(nombre);
CREATE INDEX idx_artesanos_activo ON artesanos(activo);

-- Índice de texto completo para búsquedas
CREATE INDEX idx_artesanos_busqueda ON artesanos
USING GIN (to_tsvector('spanish', nombre || ' ' || COALESCE(apellidos, '') || ' ' || COALESCE(biografia, '')));

COMMENT ON TABLE artesanos IS 'Maestros artesanos de Dolores Hidalgo';
COMMENT ON COLUMN artesanos.verificado IS 'Indica si el artesano ha sido verificado por autoridades locales';

-- =====================================================
-- PRODUCTOS DE LOS ARTESANOS
-- =====================================================

CREATE TABLE productos (
    id SERIAL PRIMARY KEY,
    artesano_id INTEGER NOT NULL REFERENCES artesanos(id) ON DELETE CASCADE,

    nombre VARCHAR(200) NOT NULL,
    descripcion TEXT,
    categoria VARCHAR(100),

    precio DECIMAL(10, 2) CHECK (precio >= 0),
    unidad VARCHAR(50) DEFAULT 'pieza',
    stock INTEGER DEFAULT 0 CHECK (stock >= 0),
    stock_disponible BOOLEAN GENERATED ALWAYS AS (stock > 0) STORED,

    foto_url TEXT,
    foto_galeria TEXT[],
    video_url TEXT,

    peso_kg DECIMAL(8, 2),
    dimensiones_cm VARCHAR(100),

    activo BOOLEAN DEFAULT true,
    destacado BOOLEAN DEFAULT false,
    visitas INTEGER DEFAULT 0,

    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ultima_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_productos_artesano ON productos(artesano_id);
CREATE INDEX idx_productos_categoria ON productos(categoria);
CREATE INDEX idx_productos_precio ON productos(precio);

COMMENT ON TABLE productos IS 'Productos creados por los artesanos';

-- =====================================================
-- TABLAS AUXILIARES (relaciones muchos a muchos)
-- =====================================================

CREATE TABLE artesano_oficios (
    artesano_id INTEGER REFERENCES artesanos(id) ON DELETE CASCADE,
    oficio_id INTEGER REFERENCES oficios(id) ON DELETE CASCADE,
    es_principal BOOLEAN DEFAULT false,
    años_experiencia INTEGER,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    PRIMARY KEY (artesano_id, oficio_id)
);

CREATE TABLE etiquetas (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(50) UNIQUE NOT NULL,
    categoria VARCHAR(50),
    activo BOOLEAN DEFAULT true
);

CREATE TABLE producto_etiquetas (
    producto_id INTEGER REFERENCES productos(id) ON DELETE CASCADE,
    etiqueta_id INTEGER REFERENCES etiquetas(id) ON DELETE CASCADE,
    PRIMARY KEY (producto_id, etiqueta_id)
);

-- =====================================================
-- DATOS INICIALES (para desarrollo)
-- =====================================================

INSERT INTO comunidades (nombre, descripcion) VALUES
('Dolores Hidalgo Centro', 'Zona centro de la ciudad'),
('Rancho El Llanito', 'Comunidad rural conocida por su alfarería'),
('Rancho La Erre', 'Comunidad con tradición textil'),
('Cieneguilla', 'Comunidad dedicada a la alfarería y bordado'),
('El Llanito', 'Famoso por sus artesanos del barro'),
('La Calavera', 'Comunidad con tradición en trabajo de cuero');

INSERT INTO oficios (nombre, categoria, descripcion) VALUES
('Alfarería', 'barro', 'Trabajo en barro y cerámica'),
('Talavera', 'barro', 'Talavera tradicional'),
('Textiles', 'textil', 'Bordados y tejidos tradicionales'),
('Trabajo en cuero', 'cuero', 'Talabartería y artículos de cuero'),
('Carpintería', 'madera', 'Muebles y artesanías en madera'),
('Herrería', 'metal', 'Trabajo artístico en metal'),
('Pintura', 'arte', 'Pintura popular y arte huichol'),
('Joyería', 'plata', 'Joyería artesanal');

INSERT INTO etiquetas (nombre, categoria) VALUES
('tradicional', 'estilo'),
('moderno', 'estilo'),
('rústico', 'estilo'),
('barro natural', 'material'),
('barro vidriado', 'material'),
('bordado a mano', 'técnica'),
('telar de cintura', 'técnica'),
('pieza única', 'disponibilidad'),
('bajo pedido', 'disponibilidad');
