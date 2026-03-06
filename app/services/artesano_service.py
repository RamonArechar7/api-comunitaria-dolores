"""
Servicio de artesanos.
Contiene toda la lógica de negocio y orquesta las operaciones.
"""
from typing import List, Dict, Any, Optional
from ..repositories.artesano_repository_impl import InMemoryArtesanoRepository
from ..models.interfaces.artesano_repository import ArtesanoRepository
from ..schemas.artesano_schema import ArtesanoSchema
from ..exceptions.api_exceptions import (
    ResourceNotFoundError,
    ValidationError,
    BusinessRuleError
)


class ArtesanoService:
    """
    Servicio que implementa la lógica de negocio para artesanos.
    Depende de una abstracción (ArtesanoRepository), no de una implementación concreta.
    """

    def __init__(self, repository: Optional[ArtesanoRepository] = None):
        """
        Inyección de dependencias: permitimos pasar un repositorio específico.
        Si no se proporciona, usamos el repositorio en memoria por defecto.
        """
        self.repository = repository or InMemoryArtesanoRepository()

    def get_all_artesanos(self) -> List[Dict[str, Any]]:
        """
        Obtiene todos los artesanos activos.
        """
        artesanos = self.repository.get_all()
        return ArtesanoSchema.serialize_many(artesanos)

    def get_artesano_by_id(self, artesano_id: int) -> Dict[str, Any]:
        """
        Obtiene un artesano por ID.

        Raises:
            ResourceNotFoundError: Si el artesano no existe
        """
        artesano = self.repository.get_by_id(artesano_id)
        if not artesano:
            raise ResourceNotFoundError('Artesano', artesano_id)

        return ArtesanoSchema.serialize(artesano)

    def create_artesano(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Crea un nuevo artesano con validaciones de negocio.

        Raises:
            ValidationError: Si los datos no pasan las validaciones
            BusinessRuleError: Si se violan reglas de negocio
        """
        # Validar datos de entrada
        errors = ArtesanoSchema.validate_create(data)
        if errors:
            raise ValidationError(errors)

        # Aplicar valores por defecto
        prepared_data = ArtesanoSchema.prepare_for_create(data)

        # Regla de negocio: Validar que no exista artesano con mismo nombre y comunidad
        existing = self.repository.find_by_comunidad(prepared_data.get('comunidad', ''))
        for artesano in existing:
            if artesano.get('nombre', '').lower() == prepared_data.get('nombre', '').lower():
                raise BusinessRuleError(
                    f"Ya existe un artesano llamado '{prepared_data['nombre']}' "
                    f"en la comunidad '{prepared_data['comunidad']}'"
                )

        # Crear el artesano
        created = self.repository.create(prepared_data)
        return ArtesanoSchema.serialize(created)

    def update_artesano(self, artesano_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actualiza un artesano existente.

        Raises:
            ResourceNotFoundError: Si el artesano no existe
            ValidationError: Si los datos no pasan las validaciones
        """
        # Verificar que existe
        existing = self.repository.get_by_id(artesano_id)
        if not existing:
            raise ResourceNotFoundError('Artesano', artesano_id)

        # Validar datos de actualización
        errors = ArtesanoSchema.validate_update(data)
        if errors:
            raise ValidationError(errors)

        # Actualizar
        updated = self.repository.update(artesano_id, data)
        return ArtesanoSchema.serialize(updated)

    def delete_artesano(self, artesano_id: int) -> None:
        """
        Elimina (desactiva) un artesano.

        Raises:
            ResourceNotFoundError: Si el artesano no existe
            BusinessRuleError: Si no se puede eliminar por reglas de negocio
        """
        # Verificar que existe
        existing = self.repository.get_by_id(artesano_id)
        if not existing:
            raise ResourceNotFoundError('Artesano', artesano_id)

        # Por ahora, eliminación física (en producción sería desactivación lógica)
        deleted = self.repository.delete(artesano_id)
        if not deleted:
            raise BusinessRuleError(f"No se pudo eliminar el artesano {artesano_id}")

    def find_artesanos_by_oficio(self, oficio: str) -> List[Dict[str, Any]]:
        """
        Busca artesanos por oficio.
        """
        artesanos = self.repository.find_by_oficio(oficio)
        return ArtesanoSchema.serialize_many(artesanos)

    def find_artesanos_by_comunidad(self, comunidad: str) -> List[Dict[str, Any]]:
        """
        Busca artesanos por comunidad.
        """
        artesanos = self.repository.find_by_comunidad(comunidad)
        return ArtesanoSchema.serialize_many(artesanos)
