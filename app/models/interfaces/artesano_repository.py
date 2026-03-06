"""
Interfaz del repositorio de artesanos.
Define el contrato que cualquier implementación debe cumplir.
"""
from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any


class ArtesanoRepository(ABC):
    """
    Interfaz para el repositorio de artesanos.
    Permite cambiar la implementación (memoria, SQL, NoSQL) sin afectar
    las capas superiores.
    """

    @abstractmethod
    def get_all(self) -> List[Dict[str, Any]]:
        """Obtiene todos los artesanos"""
        pass

    @abstractmethod
    def get_by_id(self, artesano_id: int) -> Optional[Dict[str, Any]]:
        """Obtiene un artesano por su ID"""
        pass

    @abstractmethod
    def create(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Crea un nuevo artesano"""
        pass

    @abstractmethod
    def update(self, artesano_id: int, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Actualiza un artesano existente"""
        pass

    @abstractmethod
    def delete(self, artesano_id: int) -> bool:
        """Elimina un artesano"""
        pass

    @abstractmethod
    def find_by_oficio(self, oficio: str) -> List[Dict[str, Any]]:
        """Busca artesanos por oficio"""
        pass

    @abstractmethod
    def find_by_comunidad(self, comunidad: str) -> List[Dict[str, Any]]:
        """Busca artesanos por comunidad"""
        pass
