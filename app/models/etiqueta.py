"""
Modelo de Etiqueta.
Para categorización flexible de productos.
"""
from ..extensions import db
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func


class Etiqueta(db.Model):
    __tablename__ = 'etiquetas'

    id = Column(Integer, primary_key=True)
    nombre = Column(String(50), nullable=False, unique=True)
    categoria = Column(String(50))
    activo = Column(Boolean, default=True)
    fecha_registro = Column(DateTime, server_default=func.now())

    def __repr__(self):
        return f'<Etiqueta {self.nombre}>'

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'categoria': self.categoria
        }
