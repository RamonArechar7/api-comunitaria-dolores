"""
Modelo de Artesano.
Representa a los maestros artesanos registrados.
"""
from ..extensions import db
from sqlalchemy import (
    Column, Integer, String, Text, Boolean, DateTime,
    DECIMAL, CheckConstraint, Index
)
from sqlalchemy.sql import func
from sqlalchemy.dialects.postgresql import ARRAY
from .associations import artesano_oficios


class Artesano(db.Model):
    __tablename__ = 'artesanos'

    # Columnas básicas
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    apellidos = Column(String(100))
    email = Column(String(200), unique=True)
    telefono = Column(String(20))

    # Llaves foráneas
    comunidad_id = Column(Integer, db.ForeignKey('comunidades.id', ondelete='SET NULL'))
    oficio_principal_id = Column(Integer, db.ForeignKey('oficios.id', ondelete='SET NULL'))

    # Datos profesionales
    años_experiencia = Column(Integer)
    biografia = Column(Text)
    frase_representativa = Column(String(300))

    # Multimedia
    foto_url = Column(Text)
    foto_galeria = Column(ARRAY(Text))

    # Redes sociales
    sitio_web = Column(String(200))
    facebook = Column(String(100))
    instagram = Column(String(100))
    whatsapp = Column(String(20))

    # Ubicación del taller
    taller_direccion = Column(String(300))
    taller_latitud = Column(DECIMAL(10, 8))
    taller_longitud = Column(DECIMAL(11, 8))
    como_llegar = Column(Text)

    # Estado
    verificado = Column(Boolean, default=False)
    verificado_por = Column(Integer)  # FK a usuarios (futuro)
    fecha_verificacion = Column(DateTime)
    activo = Column(Boolean, default=True)
    destacado = Column(Boolean, default=False)
    visitas = Column(Integer, default=0)

    # Auditoría
    fecha_registro = Column(DateTime, server_default=func.now())
    ultima_actualizacion = Column(DateTime, onupdate=func.now())
    registrado_por = Column(Integer)  # FK a usuarios (futuro)

    # Relaciones
    comunidad = db.relationship('Comunidad', back_populates='artesanos')
    oficio_principal = db.relationship('Oficio', foreign_keys=[oficio_principal_id])
    productos = db.relationship(
        'Producto', back_populates='artesano',
        cascade='all, delete-orphan', lazy='dynamic'
    )
    oficios_secundarios = db.relationship(
        'Oficio',
        secondary=artesano_oficios,
        backref=db.backref('artesanos_secundarios', lazy='dynamic'),
        lazy='dynamic'
    )

    # Índices y restricciones
    __table_args__ = (
        CheckConstraint(
            'años_experiencia >= 0 AND años_experiencia <= 100',
            name='check_años_experiencia_rango'
        ),
        Index('idx_artesanos_comunidad', 'comunidad_id'),
        Index('idx_artesanos_oficio_principal', 'oficio_principal_id'),
        Index('idx_artesanos_verificado', 'verificado'),
        Index('idx_artesanos_destacado', 'destacado'),
        Index('idx_artesanos_activo', 'activo'),
    )

    def __repr__(self):
        return f'<Artesano {self.nombre} {self.apellidos or ""}>'

    def to_dict(self):
        """Convierte a diccionario para respuestas API"""
        return {
            'id': self.id,
            'nombre_completo': f"{self.nombre} {self.apellidos or ''}".strip(),
            'nombre': self.nombre,
            'apellidos': self.apellidos,
            'email': self.email,
            'telefono': self.telefono,
            'comunidad': self.comunidad.to_dict() if self.comunidad else None,
            'oficio_principal': self.oficio_principal.to_dict() if self.oficio_principal else None,
            'años_experiencia': self.años_experiencia,
            'biografia': self.biografia,
            'frase_representativa': self.frase_representativa,
            'foto_url': self.foto_url,
            'foto_galeria': self.foto_galeria,
            'sitio_web': self.sitio_web,
            'facebook': self.facebook,
            'instagram': self.instagram,
            'whatsapp': self.whatsapp,
            'taller': {
                'direccion': self.taller_direccion,
                'latitud': float(self.taller_latitud) if self.taller_latitud else None,
                'longitud': float(self.taller_longitud) if self.taller_longitud else None,
                'como_llegar': self.como_llegar
            },
            'verificado': self.verificado,
            'destacado': self.destacado,
            'visitas': self.visitas,
            'activo': self.activo,
            'fecha_registro': self.fecha_registro.isoformat() if self.fecha_registro else None,
            'total_productos': self.productos.count() if hasattr(self, 'productos') else 0
        }

    def to_dict_detailed(self):
        """Versión detallada incluyendo productos y oficios secundarios"""
        data = self.to_dict()
        data['productos'] = [p.to_dict() for p in self.productos.limit(10).all()]
        data['oficios_secundarios'] = [o.to_dict() for o in self.oficios_secundarios.all()]
        return data
