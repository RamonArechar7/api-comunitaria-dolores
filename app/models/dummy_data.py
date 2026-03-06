"""
Datos de prueba para entender HTTP y REST.
En producción, esto vendrá de una base de datos.
"""

artesanos_dummy = [
    {
        'id': 1,
        'nombre': 'María Guadalupe Sánchez',
        'oficio': 'Alfarería',
        'comunidad': 'Rancho El Llanito',
        'años_experiencia': 25,
        'activo': True
    },
    {
        'id': 2,
        'nombre': 'José Luis Hernández',
        'oficio': 'Trabajo en cuero',
        'comunidad': 'Dolores Hidalgo Centro',
        'años_experiencia': 15,
        'activo': True
    },
    {
        'id': 3,
        'nombre': 'Petra Cortés',
        'oficio': 'Textiles',
        'comunidad': 'Rancho La Erre',
        'años_experiencia': 40,
        'activo': False  # Ejemplo: ya no produce, pero queremos mantener registro
    }
]
