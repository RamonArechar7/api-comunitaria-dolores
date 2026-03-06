"""
Modelo de Oficio.
Representa los oficios tradicionales de la región.
"""
from ..extensions import db
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime
from sqlalchemy.sql import func


class Oficio(db.Model):
    __tablename__ = 'oficios'

    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False, unique=True)
    descripcion = Column(Text)
    categoria = Column(String(50))
    imagen_url = Column(Text)
    activo = Column(Boolean, default=True)
    fecha_registro = Column(DateTime, server_default=func.now())

    # Relaciones
    artesanos_principal = db.relationship(
        'Artesano',
        back_populates='oficio_principal',
        foreign_keys='Artesano.oficio_principal_id',
        lazy='dynamic'
    )

    def __repr__(self):
        return f'<Oficio {self.nombre}>'

    def to_dict(self):
        return {
            'id': self.id,
            'nombre': self.nombre,
            'descripcion': self.descripcion,
            'categoria': self.categoria,
            'imagen_url': self.imagen_url,
            'activo': self.activo
        }
