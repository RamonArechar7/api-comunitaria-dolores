"""
Implementación del repositorio de artesanos usando SQLAlchemy.
"""
from typing import List, Optional, Dict, Any
from sqlalchemy import or_
from ..models.interfaces.artesano_repository import ArtesanoRepository
from ..models import Artesano, Comunidad, Oficio
from ..extensions import db


class SQLAlchemyArtesanoRepository(ArtesanoRepository):
    """
    Implementación con SQLAlchemy para base de datos real.
    """

    def get_all(self, activo: bool = True) -> List[Dict[str, Any]]:
        """Obtiene todos los artesanos activos"""
        query = Artesano.query.filter_by(activo=activo)

        # Eager loading de relaciones para evitar N+1 queries
        query = query.options(
            db.joinedload(Artesano.comunidad),
            db.joinedload(Artesano.oficio_principal)
        )

        artesanos = query.all()
        return [a.to_dict() for a in artesanos]

    def get_by_id(self, artesano_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un artesano por ID"""
        artesano = Artesano.query.get(artesano_id)
        return artesano.to_dict_detailed() if artesano else None

    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Crea un nuevo artesano"""
        artesano = Artesano(**data)
        db.session.add(artesano)
        db.session.commit()
        return artesano.to_dict_detailed()

    def update(self, artesano_id: int, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Actualiza un artesano existente"""
        artesano = Artesano.query.get(artesano_id)
        if not artesano:
            return None

        for key, value in data.items():
            if hasattr(artesano, key):
                setattr(artesano, key, value)

        db.session.commit()
        return artesano.to_dict_detailed()

    def delete(self, artesano_id: int) -> bool:
        """Elimina físicamente un artesano"""
        artesano = Artesano.query.get(artesano_id)
        if not artesano:
            return False

        db.session.delete(artesano)
        db.session.commit()
        return True

    def soft_delete(self, artesano_id: int) -> bool:
        """Desactiva un artesano (borrado lógico)"""
        artesano = Artesano.query.get(artesano_id)
        if not artesano:
            return False

        artesano.activo = False
        db.session.commit()
        return True

    def find_by_oficio(self, oficio: str) -> List[Dict[str, Any]]:
        """Busca artesanos por oficio (principal o secundario)"""
        artesanos = Artesano.query.filter(
            or_(
                Artesano.oficio_principal.has(nombre=oficio),
                Artesano.oficios_secundarios.any(nombre=oficio)
            ),
            Artesano.activo == True
        ).all()
        return [a.to_dict() for a in artesanos]

    def find_by_comunidad(self, comunidad: str) -> List[Dict[str, Any]]:
        """Busca artesanos por nombre de comunidad"""
        artesanos = Artesano.query.join(Comunidad).filter(
            Comunidad.nombre.ilike(f'%{comunidad}%'),
            Artesano.activo == True
        ).all()
        return [a.to_dict() for a in artesanos]

    def search(self, query: str) -> List[Dict[str, Any]]:
        """
        Búsqueda de texto completo en nombre, apellidos y biografía.
        """
        artesanos = Artesano.query.filter(
            or_(
                Artesano.nombre.ilike(f'%{query}%'),
                Artesano.apellidos.ilike(f'%{query}%'),
                Artesano.biografia.ilike(f'%{query}%'),
                Artesano.frase_representativa.ilike(f'%{query}%')
            ),
            Artesano.activo == True
        ).all()
        return [a.to_dict() for a in artesanos]

    def get_destacados(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Obtiene artesanos destacados"""
        artesanos = Artesano.query.filter_by(
            destacado=True,
            activo=True
        ).limit(limit).all()
        return [a.to_dict() for a in artesanos]

    def get_by_comunidad_id(self, comunidad_id: int) -> List[Dict[str, Any]]:
        """Obtiene artesanos de una comunidad específica"""
        artesanos = Artesano.query.filter_by(
            comunidad_id=comunidad_id,
            activo=True
        ).all()
        return [a.to_dict() for a in artesanos]

    def increment_visitas(self, artesano_id: int) -> None:
        """Incrementa el contador de visitas"""
        Artesano.query.filter_by(id=artesano_id).update(
            {Artesano.visitas: Artesano.visitas + 1}
        )
        db.session.commit()
