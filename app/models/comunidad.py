"""
Modelo de Comunidad.
Representa las comunidades, ranchos y colonias de Dolores Hidalgo.
"""
from ..extensions import db
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, DECIMAL
from sqlalchemy.sql import func


class Comunidad(db.Model):
    __tablename__ = 'comunidades'

    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False, unique=True)
    municipio = Column(String(100), nullable=False, default='Dolores Hidalgo')
    descripcion = Column(Text)
    latitud = Column(DECIMAL(10, 8))
    longitud = Column(DECIMAL(11, 8))
    activo = Column(Boolean, default=True)
    fecha_registro = Column(DateTime, server_default=func.now())

    # Relaciones
    artesanos = db.relationship('Artesano', back_populates='comunidad', lazy='dynamic')

    def __repr__(self):
        return f'<Comunidad {self.nombre}>'

    def to_dict(self):
        """Convierte el modelo a diccionario para respuestas JSON"""
        return {
            'id': self.id,
            'nombre': self.nombre,
            'municipio': self.municipio,
            'descripcion': self.descripcion,
            'latitud': float(self.latitud) if self.latitud else None,
            'longitud': float(self.longitud) if self.longitud else None,
            'activo': self.activo,
            'total_artesanos': self.artesanos.count() if hasattr(self, 'artesanos') else 0
        }
