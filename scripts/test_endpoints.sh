#!/bin/bash
# Script para probar todos los endpoints de artesanos

GREEN='\033[0;32m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color
BASE_URL="http://localhost:5000/api"

echo -e "${BLUE}🧪 Probando API Comunitaria Dolores Hidalgo${NC}\n"

# 1. Health check
echo -e "${GREEN}1. Verificando salud de la API...${NC}"
curl -s "$BASE_URL/health/" | python -m json.tool
echo ""

# 2. Listar artesanos
echo -e "${GREEN}2. Listando todos los artesanos...${NC}"
curl -s "$BASE_URL/artesanos/" | python -m json.tool
echo ""

# 3. Crear un nuevo artesano
echo -e "${GREEN}3. Creando nuevo artesano...${NC}"
curl -s -X POST "$BASE_URL/artesanos/" \
  -H "Content-Type: application/json" \
  -d "{\"nombre\": \"Juan Pérez\", \"oficio\": \"Carpintero\", \"comunidad\": \"Centro\", \"años_experiencia\": 10}" | python -m json.tool
echo ""

# 4. Crear artesano con datos inválidos (debe fallar)
echo -e "${RED}4. Probando validación (años negativos)...${NC}"
curl -s -X POST "$BASE_URL/artesanos/" \
  -H "Content-Type: application/json" \
  -d "{\"nombre\": \"Test\", \"oficio\": \"Test\", \"años_experiencia\": -5}" | python -m json.tool
echo ""

# 5. Obtener artesano específico (ID 1)
echo -e "${GREEN}5. Obteniendo artesano ID 1...${NC}"
curl -s "$BASE_URL/artesanos/1" | python -m json.tool
echo ""

# 6. Actualizar artesano (PATCH)
echo -e "${GREEN}6. Actualizando parcialmente artesano ID 1...${NC}"
curl -s -X PATCH "$BASE_URL/artesanos/1" \
  -H "Content-Type: application/json" \
  -d "{\"años_experiencia\": 26}" | python -m json.tool
echo ""

# 7. Buscar por oficio
echo -e "${GREEN}7. Buscando artesanos por oficio 'Alfarería'...${NC}"
curl -s "$BASE_URL/artesanos/?oficio=Alfarería" | python -m json.tool
echo ""

# 8. Eliminar artesano
echo -e "${RED}8. Eliminando artesano ID 3...${NC}"
curl -s -X DELETE "$BASE_URL/artesanos/3" -w "\nHTTP Status: %{http_code}\n"
echo ""

# 9. Verificar que ya no existe
echo -e "${RED}9. Verificando que artesano ID 3 ya no existe...${NC}"
curl -s "$BASE_URL/artesanos/3" | python -m json.tool
echo ""

echo -e "${BLUE}✅ Pruebas completadas${NC}"
