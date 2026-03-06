"""
Modelo de Producto.
Representa las piezas creadas por los artesanos.
"""
from ..extensions import db
from sqlalchemy import (
    Column, Integer, String, Text, Boolean, DateTime,
    DECIMAL, CheckConstraint, Index
)
from sqlalchemy.sql import func
from sqlalchemy.dialects.postgresql import ARRAY
from .associations import producto_etiquetas


class Producto(db.Model):
    __tablename__ = 'productos'

    id = Column(Integer, primary_key=True)
    artesano_id = Column(
        Integer,
        db.ForeignKey('artesanos.id', ondelete='CASCADE'),
        nullable=False
    )

    # Información básica
    nombre = Column(String(200), nullable=False)
    descripcion = Column(Text)
    categoria = Column(String(100))

    # Precios y disponibilidad
    precio = Column(DECIMAL(10, 2))
    unidad = Column(String(50), default='pieza')
    stock = Column(Integer, default=0)

    # Multimedia
    foto_url = Column(Text)
    foto_galeria = Column(ARRAY(Text))
    video_url = Column(Text)

    # Dimensiones
    peso_kg = Column(DECIMAL(8, 2))
    dimensiones_cm = Column(String(100))

    # Estado
    activo = Column(Boolean, default=True)
    destacado = Column(Boolean, default=False)
    visitas = Column(Integer, default=0)

    # Auditoría
    fecha_registro = Column(DateTime, server_default=func.now())
    ultima_actualizacion = Column(DateTime, onupdate=func.now())

    # Relaciones
    artesano = db.relationship('Artesano', back_populates='productos')
    etiquetas = db.relationship(
        'Etiqueta',
        secondary=producto_etiquetas,
        backref=db.backref('productos', lazy='dynamic'),
        lazy='dynamic'
    )

    # Restricciones e índices
    __table_args__ = (
        CheckConstraint('precio >= 0', name='check_precio_positivo'),
        CheckConstraint('stock >= 0', name='check_stock_positivo'),
        Index('idx_productos_artesano', 'artesano_id'),
        Index('idx_productos_categoria', 'categoria'),
        Index('idx_productos_precio', 'precio'),
    )

    def __repr__(self):
        return f'<Producto {self.nombre}>'

    def to_dict(self):
        """Convierte a diccionario para respuestas API"""
        return {
            'id': self.id,
            'artesano_id': self.artesano_id,
            'nombre': self.nombre,
            'descripcion': self.descripcion,
            'categoria': self.categoria,
            'precio': float(self.precio) if self.precio else None,
            'unidad': self.unidad,
            'stock': self.stock,
            'disponible': self.stock > 0,
            'foto_url': self.foto_url,
            'foto_galeria': self.foto_galeria,
            'video_url': self.video_url,
            'peso_kg': float(self.peso_kg) if self.peso_kg else None,
            'dimensiones_cm': self.dimensiones_cm,
            'destacado': self.destacado,
            'activo': self.activo,
            'fecha_registro': self.fecha_registro.isoformat() if self.fecha_registro else None,
            'etiquetas': [e.to_dict() for e in self.etiquetas.limit(10).all()]
        }
