-- =====================================================
-- DATOS DE EJEMPLO PARA DESARROLLO
-- Artesanos ficticios de Dolores Hidalgo
-- =====================================================

-- Insertar artesanos de ejemplo
INSERT INTO artesanos (
    nombre, apellidos, email, telefono,
    comunidad_id, oficio_principal_id,
    años_experiencia, biografia,
    foto_url, sitio_web,
    facebook, instagram,
    verificado, destacado,
    taller_direccion
) VALUES
(
    'María Guadalupe', 'Sánchez López',
    'maria.sanchez@email.com', '418-123-4567',
    (SELECT id FROM comunidades WHERE nombre = 'Rancho El Llanito'),
    (SELECT id FROM oficios WHERE nombre = 'Alfarería'),
    25,
    'Doña María heredó el oficio de su abuela. Sus piezas de barro natural son reconocidas por su acabado tradicional y los diseños que representan la historia de la comunidad.',
    'https://ejemplo.com/fotos/maria-sanchez.jpg',
    'https://artesaniasmaria.com',
    'artesanias.maria',
    '@alfareria.maria',
    true, true,
    'Camino Real #45, Rancho El Llanito'
),
(
    'José Luis', 'Hernández Gómez',
    'jose.hernandez@email.com', '418-234-5678',
    (SELECT id FROM comunidades WHERE nombre = 'Dolores Hidalgo Centro'),
    (SELECT id FROM oficios WHERE nombre = 'Trabajo en cuero'),
    15,
    'Especialista en talabartería tradicional. Sus cinturones y monturas son utilizados por charros de toda la región.',
    'https://ejemplo.com/fotos/jose-hernandez.jpg',
    'https://talabarteriajl.com',
    'talabarteria.jl',
    '@cuero.jose',
    true, false,
    'Calle Hidalgo #123, Centro'
),
(
    'Petra', 'Cortés Mendoza',
    'petra.cortes@email.com', '418-345-6789',
    (SELECT id FROM comunidades WHERE nombre = 'Rancho La Erre'),
    (SELECT id FROM oficios WHERE nombre = 'Textiles'),
    40,
    'Maestra del bordado tradicional. Sus blusas y vestidos conservan técnicas prehispánicas transmitidas por generaciones.',
    'https://ejemplo.com/fotos/petra-cortes.jpg',
    NULL,
    NULL,
    '@textiles.petra',
    true, true,
    'Camino Real #78, Rancho La Erre'
),
(
    'Miguel Ángel', 'Rodríguez Pérez',
    'miguel.rodriguez@email.com', '418-456-7890',
    (SELECT id FROM comunidades WHERE nombre = 'Cieneguilla'),
    (SELECT id FROM oficios WHERE nombre = 'Carpintería'),
    20,
    'Creador de muebles rústicos con maderas de la región. Cada pieza es única y tallada a mano.',
    'https://ejemplo.com/fotos/miguel-rodriguez.jpg',
    'https://mueblesrústicos.com',
    'muebles.rusticos.miguel',
    '@carpinteria.miguel',
    false, false,
    'Carr. a San Luis #456, Cieneguilla'
);

-- Insertar productos
INSERT INTO productos (
    artesano_id, nombre, descripcion, precio,
    categoria, foto_url, stock, destacado
) VALUES
(
    (SELECT id FROM artesanos WHERE email = 'maria.sanchez@email.com'),
    'Olla de barro tradicional',
    'Olla de barro natural para cocinar frijoles. Hecha a mano, sellada naturalmente.',
    350.00,
    'olla',
    'https://ejemplo.com/fotos/olla-barro.jpg',
    5,
    true
),
(
    (SELECT id FROM artesanos WHERE email = 'maria.sanchez@email.com'),
    'Plato decorativo',
    'Plato con diseños tradicionales de la región. Ideal para decoración.',
    120.00,
    'plato',
    'https://ejemplo.com/fotos/plato-decorativo.jpg',
    10,
    false
),
(
    (SELECT id FROM artesanos WHERE email = 'jose.hernandez@email.com'),
    'Cinturón piteado',
    'Cinturón de cuero con piteado tradicional. Hecho a mano.',
    850.00,
    'cinturón',
    'https://ejemplo.com/fotos/cinturon-piteado.jpg',
    3,
    true
),
(
    (SELECT id FROM artesanos WHERE email = 'petra.cortes@email.com'),
    'Blusa bordada tradicional',
    'Blusa de manta con bordados de flores. Hecha a mano.',
    450.00,
    'blusa',
    'https://ejemplo.com/fotos/blusa-bordada.jpg',
    2,
    true
),
(
    (SELECT id FROM artesanos WHERE email = 'petra.cortes@email.com'),
    'Servilleta bordada',
    'Juego de 6 servilletas bordadas a mano.',
    280.00,
    'textil hogar',
    'https://ejemplo.com/fotos/servilletas.jpg',
    8,
    false
);

-- Asignar oficios secundarios
INSERT INTO artesano_oficios (artesano_id, oficio_id, es_principal, años_experiencia)
SELECT
    a.id,
    o.id,
    false,
    10
FROM artesanos a, oficios o
WHERE a.nombre = 'María Guadalupe'
  AND o.nombre = 'Talavera';

-- Asignar etiquetas a productos
INSERT INTO producto_etiquetas (producto_id, etiqueta_id)
SELECT
    p.id,
    e.id
FROM productos p, etiquetas e
WHERE p.nombre = 'Olla de barro tradicional'
  AND e.nombre IN ('tradicional', 'barro natural', 'pieza única');
