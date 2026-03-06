#!/bin/bash
# Script para iniciar entorno de desarrollo

echo "🚀 Iniciando API Comunitaria Dolores Hidalgo (Desarrollo)"

# Verificar que estamos en entorno virtual
if [ -z "$VIRTUAL_ENV" ]; then
    echo "❌ No estás en un entorno virtual"
    echo "   Actívalo con: source venv/bin/activate"
    exit 1
fi

# Verificar que existe .env, si no, crear desde ejemplo
if [ ! -f .env ]; then
    echo "📝 Creando archivo .env desde .env.example"
    cp .env.example .env
    echo "⚠️  Revisa y configura las variables en .env"
fi

# Crear directorio de logs si no existe
mkdir -p logs

# Ejecutar la aplicación
echo "📡 Servidor iniciado en http://localhost:5000"
echo "📝 Logs en logs/api.log"

python run.py
