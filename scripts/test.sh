#!/bin/bash
# Script para ejecutar pruebas

echo "🧪 Ejecutando pruebas..."

# Activar modo verbose para ver detalles
pytest tests/ -v --cov=app --cov-report=term

echo "✅ Pruebas completadas"
