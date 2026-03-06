"""
Fábrica de aplicaciones con soporte completo para extensiones.
"""
from flask import Flask, jsonify
from .config import config_by_name
from .extensions import configure_extensions
import logging
from logging.handlers import RotatingFileHandler
import os


def setup_logging(app):
    """Configura logging profesional"""
    if not os.path.exists('logs'):
        os.mkdir('logs')

    formatter = logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    )

    # Handler para archivo con rotación
    file_handler = RotatingFileHandler(
        app.config['LOG_FILE'],
        maxBytes=1024 * 1024,  # 1MB
        backupCount=10
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(getattr(logging, app.config['LOG_LEVEL']))

    # Handler para consola
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.DEBUG if app.debug else logging.INFO)

    # Aplicar handlers
    app.logger.addHandler(file_handler)
    app.logger.addHandler(console_handler)
    app.logger.setLevel(logging.DEBUG)

    app.logger.info('Logging configurado correctamente')


def register_blueprints(app):
    """Registra todos los blueprints de la aplicación"""
    from .routes import health_bp, artesanos_bp, errors_bp

    blueprints = [
        (health_bp, ''),
        (artesanos_bp, ''),
        (errors_bp, '')
    ]

    for blueprint, prefix in blueprints:
        app.register_blueprint(blueprint, url_prefix=prefix)
        app.logger.debug(f"Blueprint registrado: {blueprint.name}")


def register_error_handlers(app):
    """Registra manejadores de errores globales"""
    from .exceptions.api_exceptions import APIError

    @app.errorhandler(APIError)
    def handle_api_error(error):
        """Manejador para excepciones personalizadas de API"""
        response = jsonify(error.to_dict())
        response.status_code = error.status_code
        return response

    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            'error': 'not_found',
            'message': 'Recurso no encontrado',
            'status_code': 404
        }), 404

    @app.errorhandler(405)
    def method_not_allowed(error):
        return jsonify({
            'error': 'method_not_allowed',
            'message': 'El verbo HTTP utilizado no está soportado para esta URL',
            'status_code': 405
        }), 405

    @app.errorhandler(500)
    def internal_error(error):
        app.logger.error(f"Error interno: {error}")
        return jsonify({
            'error': 'internal_server_error',
            'message': 'Error interno del servidor',
            'status_code': 500
        }), 500


def create_app(config_name='dev'):
    """Crea y configura la aplicación Flask"""
    app = Flask(__name__)

    # Cargar configuración
    app.config.from_object(config_by_name[config_name])

    # Configurar logging (temprano para capturar todo)
    setup_logging(app)

    # Configurar extensiones (base de datos, etc.)
    configure_extensions(app)

    # Registrar blueprints
    register_blueprints(app)

    # Registrar manejadores de error
    register_error_handlers(app)

    app.logger.info(f"⚙️  {app.config['PROJECT_NAME']} iniciada correctamente")
    app.logger.info(f"🔧 Modo: {config_name}")
    app.logger.info(f"📡 API Versión: {app.config['API_VERSION']}")

    return app
