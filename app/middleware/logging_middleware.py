"""
Middleware para logging de todas las peticiones.
"""
from flask import request
import time
import logging
from functools import wraps

logger = logging.getLogger(__name__)


def log_request_response(f):
    """
    Decorador para loggear detalles de cada petición y respuesta.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Tiempo de inicio
        start_time = time.time()

        # Log de petición entrante
        logger.info(f"→ {request.method} {request.path} - IP: {request.remote_addr}")

        # Log de headers (sin datos sensibles)
        safe_headers = {k: v for k, v in request.headers.items()
                       if k.lower() not in ['authorization', 'cookie']}
        logger.debug(f"Headers: {safe_headers}")

        # Log de body (limitado para no saturar logs)
        if request.is_json and request.get_json(silent=True):
            body = request.get_json()
            logger.debug(f"Body: {body}")

        # Ejecutar la función
        try:
            response = f(*args, **kwargs)

            # Calcular tiempo de respuesta
            duration = time.time() - start_time

            # Log de respuesta exitosa
            if isinstance(response, tuple) and len(response) >= 2:
                status_code = response[1]
            else:
                status_code = 200

            logger.info(f"← {request.method} {request.path} - {status_code} - {duration:.3f}s")

            return response

        except Exception as e:
            # Log de error
            duration = time.time() - start_time
            logger.error(f"✗ {request.method} {request.path} - Error: {str(e)} - {duration:.3f}s")
            raise

    return decorated_function
