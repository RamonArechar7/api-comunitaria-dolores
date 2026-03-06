# API Comunitaria Dolores Hidalgo

Sistema backend para apoyar digitalmente a la comunidad de Dolores Hidalgo, Guanajuato.

## 🚀 Inicio Rápido

### Requisitos
- Python 3.9+
- pip
- git

### Instalación

1. Clonar repositorio
```bash
git clone https://github.com/tuorg/api-comunitaria-dolores.git
cd api-comunitaria-dolores
```

2. Crear entorno virtual
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows
```

3. Instalar dependencias
```bash
pip install -r requirements/dev.txt
```

4. Configurar variables de entorno
```bash
cp .env.example .env
# Editar .env según necesidad
```

5. Ejecutar
```bash
python run.py
```

## 📁 Estructura del Proyecto
```
api-comunitaria-dolores/
├── app/               # Código principal
├── scripts/           # Scripts de automatización
├── tests/             # Pruebas
├── logs/              # Archivos de log
├── requirements/      # Dependencias por ambiente
└── .env.example       # Plantilla de configuración
```

## 🛠️ Comandos Útiles
- `python run.py` - Inicia servidor de desarrollo
- `scripts/dev.sh` - Inicia servidor de desarrollo (Linux/Mac)
- `scripts/lint.sh` - Verifica calidad de código
- `scripts/format.sh` - Formatea código automáticamente
- `scripts/test.sh` - Ejecuta pruebas

## 📚 Documentación de la API
[En desarrollo]

## 🤝 Contribuir
Ver CONTRIBUTING.md

## 📄 Licencia
MIT
