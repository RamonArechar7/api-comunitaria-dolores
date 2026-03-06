#!/usr/bin/env python
"""
Cliente de prueba para la API.
Útil para integración continua y pruebas automatizadas.
"""
import requests
import json
import sys
from typing import Dict, Any

BASE_URL = "http://localhost:5000/api"


class APITestClient:
    """Cliente de prueba para la API comunitaria"""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()

    def health_check(self) -> Dict[str, Any]:
        """Verifica salud de la API"""
        response = self.session.get(f"{self.base_url}/health/")
        return response.json()

    def list_artesanos(self) -> Dict[str, Any]:
        """Lista todos los artesanos"""
        response = self.session.get(f"{self.base_url}/artesanos/")
        return response.json()

    def get_artesano(self, artesano_id: int) -> Dict[str, Any]:
        """Obtiene un artesano específico"""
        response = self.session.get(f"{self.base_url}/artesanos/{artesano_id}")
        return response.json()

    def create_artesano(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Crea un nuevo artesano"""
        response = self.session.post(
            f"{self.base_url}/artesanos/",
            json=data
        )
        return response.json()

    def update_artesano(self, artesano_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        """Actualiza un artesano"""
        response = self.session.patch(
            f"{self.base_url}/artesanos/{artesano_id}",
            json=data
        )
        return response.json()

    def delete_artesano(self, artesano_id: int) -> bool:
        """Elimina un artesano"""
        response = self.session.delete(f"{self.base_url}/artesanos/{artesano_id}")
        return response.status_code == 204

    def search_by_oficio(self, oficio: str) -> Dict[str, Any]:
        """Busca artesanos por oficio"""
        response = self.session.get(
            f"{self.base_url}/artesanos/",
            params={'oficio': oficio}
        )
        return response.json()


def run_tests():
    """Ejecuta pruebas básicas"""
    client = APITestClient()

    print("🧪 Probando API Comunitaria Dolores Hidalgo\n")

    # Test 1: Health check
    print("1. Health check:")
    health = client.health_check()
    print(f"   {health}\n")

    # Test 2: Crear artesano
    print("2. Creando artesano de prueba:")
    nuevo = client.create_artesano({
        'nombre': 'Juan Pérez',
        'oficio': 'Carpintero',
        'comunidad': 'Centro',
        'años_experiencia': 10
    })
    print(f"   Creado ID: {nuevo.get('data', {}).get('id')}\n")

    # Test 3: Listar todos
    print("3. Listando artesanos:")
    lista = client.list_artesanos()
    print(f"   Total: {lista.get('total', 0)}\n")

    # Test 4: Buscar por oficio
    print("4. Buscando carpinteros:")
    carpinteros = client.search_by_oficio('Carpintero')
    print(f"   Encontrados: {carpinteros.get('total', 0)}\n")

    print("✅ Pruebas completadas")


if __name__ == "__main__":
    try:
        run_tests()
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar a la API")
        print("   Asegúrate de que el servidor está corriendo en http://localhost:5000")
        sys.exit(1)
