#!/bin/bash
# Script para verificar calidad de código

echo "🔍 Verificando calidad de código..."

echo "📏 Black (formato):"
black --check app/ tests/

echo -e "\n🔎 Flake8 (errores):"
flake8 app/ tests/

echo -e "\n📊 MyPy (tipos):"
mypy app/ --ignore-missing-imports

echo -e "\n✅ Verificación completada"
