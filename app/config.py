"""
Configuración mejorada usando variables de entorno.
Esto permite tener diferentes configuraciones sin modificar código.
"""
import os
from dotenv import load_dotenv

# Cargar variables de entorno desde .env (solo desarrollo)
load_dotenv()

class Config:
    """Configuración base"""
    # Información del proyecto
    PROJECT_NAME = "API Comunitaria Dolores Hidalgo"
    API_VERSION = "v1"
    FLASK_CONFIG = os.getenv('FLASK_CONFIG', 'dev')

    # Seguridad
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-key-do-not-use-in-production')

    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FILE = os.getenv('LOG_FILE', 'logs/api.log')

    # Base de datos
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_size': 10,
        'pool_recycle': 3600,
        'pool_pre_ping': True,
    }

    # Debug por defecto
    DEBUG = False
    TESTING = False


class DevelopmentConfig(Config):
    """Configuración para desarrollo"""
    DEBUG = True
    FLASK_CONFIG = 'dev'
    LOG_LEVEL = 'DEBUG'

    # Base de datos de desarrollo
    DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://admin:desarrollo123@localhost:5432/api_comunitaria')
    SQLALCHEMY_DATABASE_URI = DATABASE_URL


class ProductionConfig(Config):
    """Configuración para producción"""
    DEBUG = False
    FLASK_CONFIG = 'prod'

    SECRET_KEY = os.getenv('SECRET_KEY', '')
    DATABASE_URL = os.getenv('DATABASE_URL', '')
    SQLALCHEMY_DATABASE_URI = DATABASE_URL


class TestingConfig(Config):
    """Configuración para pruebas"""
    TESTING = True
    DEBUG = True
    FLASK_CONFIG = 'test'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    SQLALCHEMY_ENGINE_OPTIONS = {}


# Diccionario para seleccionar configuración por ambiente
config_by_name = {
    'dev': DevelopmentConfig,
    'prod': ProductionConfig,
    'test': TestingConfig
}

# Obtener configuración activa
active_config = config_by_name.get(
    os.getenv('FLASK_CONFIG', 'dev'),
    DevelopmentConfig
)
