#!/usr/bin/env python
"""
Script para inicializar la base de datos.
Útil para desarrollo y pruebas.
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from app.extensions import db
from app.models import Comunidad, Oficio, Artesano, Producto, Etiqueta


def init_db():
    """Inicializa la base de datos con las tablas y datos de ejemplo"""
    app = create_app('dev')

    with app.app_context():
        print("🗑️  Eliminando tablas existentes...")
        db.drop_all()

        print("🏗️  Creando tablas...")
        db.create_all()

        print("📦 Cargando datos de ejemplo...")

        # Crear comunidades
        comunidades = [
            Comunidad(nombre='Dolores Hidalgo Centro', descripcion='Zona centro de la ciudad'),
            Comunidad(nombre='Rancho El Llanito', descripcion='Comunidad rural conocida por su alfarería'),
            Comunidad(nombre='Rancho La Erre', descripcion='Comunidad con tradición textil'),
            Comunidad(nombre='Cieneguilla', descripcion='Comunidad dedicada a la alfarería y bordado'),
        ]
        db.session.add_all(comunidades)

        # Crear oficios
        oficios = [
            Oficio(nombre='Alfarería', categoria='barro', descripcion='Trabajo en barro y cerámica'),
            Oficio(nombre='Textiles', categoria='textil', descripcion='Bordados y tejidos tradicionales'),
            Oficio(nombre='Trabajo en cuero', categoria='cuero', descripcion='Talabartería y artículos de cuero'),
        ]
        db.session.add_all(oficios)

        # Crear etiquetas
        etiquetas = [
            Etiqueta(nombre='tradicional', categoria='estilo'),
            Etiqueta(nombre='barro natural', categoria='material'),
            Etiqueta(nombre='pieza única', categoria='disponibilidad'),
        ]
        db.session.add_all(etiquetas)

        db.session.commit()
        print("✅ Base de datos inicializada correctamente")


if __name__ == '__main__':
    init_db()
