"""
Excepciones personalizadas para la API.
Permiten manejo consistente de errores en toda la aplicación.
"""


class APIError(Exception):
    """Excepción base para errores de API"""

    def __init__(self, message: str, status_code: int = 400, payload: dict = None):
        super().__init__()
        self.message = message
        self.status_code = status_code
        self.payload = payload or {}

    def to_dict(self) -> dict:
        """Convierte la excepción a diccionario para respuesta JSON"""
        rv = dict(self.payload)
        rv['error'] = self.__class__.__name__
        rv['message'] = self.message
        rv['status_code'] = self.status_code
        return rv


class ResourceNotFoundError(APIError):
    """Excepción para recursos no encontrados"""
    def __init__(self, resource: str, resource_id):
        super().__init__(
            message=f"{resource} con id {resource_id} no encontrado",
            status_code=404
        )


class ValidationError(APIError):
    """Excepción para errores de validación"""
    def __init__(self, errors: dict):
        super().__init__(
            message="Error de validación",
            status_code=400,
            payload={'validation_errors': errors}
        )


class BusinessRuleError(APIError):
    """Excepción para violaciones de reglas de negocio"""
    def __init__(self, message: str):
        super().__init__(
            message=message,
            status_code=422  # Unprocessable Entity
        )


class DuplicateResourceError(APIError):
    """Excepción para recursos duplicados"""
    def __init__(self, resource: str, field: str, value):
        super().__init__(
            message=f"{resource} con {field} '{value}' ya existe",
            status_code=409  # Conflict
        )
