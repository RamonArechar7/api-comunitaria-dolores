"""
Punto de entrada para ejecutar la aplicación en desarrollo.
En producción, se usaría un servidor WSGI como Gunicorn.
"""
from app import create_app
import os

# Determinar ambiente desde variable de entorno (seguro para producción)
config_name = os.getenv('FLASK_CONFIG', 'dev')
app = create_app(config_name)

if __name__ == '__main__':
    # Solo para desarrollo: servidor integrado de Flask
    # En producción, NUNCA usar este servidor
    app.run(
        host='0.0.0.0',  # Escucha en todas las interfaces
        port=5000,        # Puerto estándar para desarrollo
        debug=app.config['DEBUG']  # Debug mode desde configuración
    )
