"""
Extensiones de Flask inicializadas.
Patrón: Inicialización diferida para evitar dependencias circulares.
"""
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# Crear instancias de extensiones (sin inicializar)
db = SQLAlchemy()
migrate = Migrate()


def configure_extensions(app):
    """
    Configura todas las extensiones de Flask.

    Args:
        app: Instancia de la aplicación Flask
    """
    # Configurar SQLAlchemy
    db.init_app(app)

    # Configurar Migrate
    migrate.init_app(app, db)

    app.logger.info("✅ Extensiones configuradas correctamente")
