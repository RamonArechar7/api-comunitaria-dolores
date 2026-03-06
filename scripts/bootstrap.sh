#!/bin/bash
# Script completo para configurar el proyecto desde cero

echo "🎯 Configurando API Comunitaria Dolores Hidalgo"

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 no está instalado"
    exit 1
fi

# Crear entorno virtual
echo "📦 Creando entorno virtual..."
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate

# Actualizar pip
echo "📦 Actualizando pip..."
pip install --upgrade pip setuptools wheel

# Instalar dependencias
echo "📦 Instalando dependencias de desarrollo..."
pip install -r requirements/dev.txt

# Crear archivo .env si no existe
if [ ! -f .env ]; then
    echo "📝 Creando archivo .env"
    cp .env.example .env
fi

# Crear directorio de logs
mkdir -p logs

# Configurar pre-commit
echo "🔧 Configurando pre-commit hooks..."
pre-commit install

# Mensaje de éxito
echo ""
echo "✅ Configuración completada exitosamente"
echo ""
echo "Para iniciar el servidor:"
echo "  source venv/bin/activate"
echo "  ./scripts/dev.sh"
echo ""
echo "Para ejecutar pruebas:"
echo "  ./scripts/test.sh"
