"""
Modelos de base de datos.
Exportamos todos los modelos para facilitar importaciones.
"""
from .comunidad import Comunidad
from .oficio import Oficio
from .artesano import Artesano
from .producto import Producto
from .etiqueta import Etiqueta
from .associations import artesano_oficios, producto_etiquetas
