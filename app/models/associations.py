"""
Tablas de asociación para relaciones muchos-a-muchos.
"""
from ..extensions import db
from sqlalchemy import Column, Integer, Boolean, DateTime
from sqlalchemy.sql import func

# Artesanos pueden tener múltiples oficios (secundarios)
artesano_oficios = db.Table('artesano_oficios',
    Column('artesano_id', Integer, db.ForeignKey('artesanos.id', ondelete='CASCADE'), primary_key=True),
    Column('oficio_id', Integer, db.ForeignKey('oficios.id', ondelete='CASCADE'), primary_key=True),
    Column('es_principal', Boolean, default=False),
    Column('años_experiencia', Integer),
    Column('fecha_registro', DateTime, server_default=func.now())
)

# Productos pueden tener múltiples etiquetas
producto_etiquetas = db.Table('producto_etiquetas',
    Column('producto_id', Integer, db.ForeignKey('productos.id', ondelete='CASCADE'), primary_key=True),
    Column('etiqueta_id', Integer, db.ForeignKey('etiquetas.id', ondelete='CASCADE'), primary_key=True)
)
