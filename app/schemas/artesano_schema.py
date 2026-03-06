"""
Esquemas para validación y serialización de artesanos.
Usaremos estos DTOs (Data Transfer Objects) para controlar
qué datos entran y salen de nuestra API.
"""
from typing import Dict, Any, Optional, List


class ArtesanoSchema:
    """
    Esquema para validar datos de artesano.
    En el futuro, esto podría ser reemplazado por Marshmallow o Pydantic.
    """

    # Campos requeridos y sus tipos
    REQUIRED_FIELDS = ['nombre', 'oficio']

    # Tipos esperados para validación
    FIELD_TYPES = {
        'nombre': str,
        'oficio': str,
        'comunidad': str,
        'años_experiencia': int,
        'activo': bool
    }

    # Valores por defecto
    DEFAULTS = {
        'comunidad': 'No especificada',
        'años_experiencia': 0,
        'activo': True
    }

    @classmethod
    def validate_create(cls, data: Dict[str, Any]) -> Dict[str, List[str]]:
        """
        Valida datos para creación de artesano.

        Returns:
            Diccionario con errores por campo
        """
        errors = {}

        # Validar campos requeridos
        for field in cls.REQUIRED_FIELDS:
            if field not in data:
                errors[field] = ['Campo requerido']
            elif not isinstance(data[field], cls.FIELD_TYPES[field]):
                errors[field] = [f'Debe ser de tipo {cls.FIELD_TYPES[field].__name__}']

        # Validar tipos de campos opcionales si están presentes
        for field, expected_type in cls.FIELD_TYPES.items():
            if field in data and field not in errors:
                if not isinstance(data[field], expected_type):
                    errors[field] = [f'Debe ser de tipo {expected_type.__name__}']

        # Validaciones específicas de negocio
        if 'años_experiencia' in data and data['años_experiencia'] < 0:
            errors['años_experiencia'] = ['No puede ser negativo']

        if 'años_experiencia' in data and data['años_experiencia'] > 100:
            errors['años_experiencia'] = ['Valor poco realista']

        return errors

    @classmethod
    def validate_update(cls, data: Dict[str, Any]) -> Dict[str, List[str]]:
        """
        Valida datos para actualización (campos opcionales).
        """
        errors = {}

        # Validar tipos si están presentes
        for field, value in data.items():
            if field in cls.FIELD_TYPES:
                if not isinstance(value, cls.FIELD_TYPES[field]):
                    errors[field] = [f'Debe ser de tipo {cls.FIELD_TYPES[field].__name__}']

        # Validaciones específicas
        if 'años_experiencia' in data:
            if data['años_experiencia'] < 0:
                errors['años_experiencia'] = ['No puede ser negativo']
            elif data['años_experiencia'] > 100:
                errors['años_experiencia'] = ['Valor poco realista']

        return errors

    @classmethod
    def prepare_for_create(cls, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Prepara datos para creación aplicando defaults.
        """
        prepared = cls.DEFAULTS.copy()
        prepared.update(data)
        return prepared

    @classmethod
    def serialize(cls, artesano: Dict[str, Any]) -> Dict[str, Any]:
        """
        Serializa un artesano para respuesta API.
        Controla exactamente qué campos se exponen.
        """
        return {
            'id': artesano.get('id'),
            'nombre': artesano.get('nombre'),
            'oficio': artesano.get('oficio'),
            'comunidad': artesano.get('comunidad'),
            'años_experiencia': artesano.get('años_experiencia'),
            'activo': artesano.get('activo', True)
        }

    @classmethod
    def serialize_many(cls, artesanos: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Serializa múltiples artesanos"""
        return [cls.serialize(a) for a in artesanos]
