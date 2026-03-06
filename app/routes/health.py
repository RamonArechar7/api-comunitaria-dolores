"""
Blueprint para endpoints de salud del sistema.
Permite verificar que la API está funcionando correctamente.
"""
from flask import Blueprint, jsonify
from datetime import datetime

health_bp = Blueprint('health', __name__, url_prefix='/api/health')


@health_bp.route('/', methods=['GET'])
def health_check():
    """
    GET /api/health/

    Verifica que la API está funcionando.

    Returns:
        200: Estado de la API
    """
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'service': 'API Comunitaria Dolores Hidalgo',
        'version': 'v1'
    }), 200


@health_bp.route('/ping', methods=['GET'])
def ping():
    """
    GET /api/health/ping

    Endpoint mínimo para verificar conectividad.

    Returns:
        200: pong
    """
    return jsonify({'message': 'pong'}), 200
