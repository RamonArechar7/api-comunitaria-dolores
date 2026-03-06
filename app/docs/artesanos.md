# API de Artesanos

## Endpoints

### `GET /api/artesanos/`

Lista todos los artesanos registrados.

**Parámetros de consulta (opcionales):**
- `oficio`: Filtrar por oficio
- `comunidad`: Filtrar por comunidad

**Respuesta exitosa (200 OK):**
```json
{
  "success": true,
  "message": "Listado completo de artesanos",
  "data": [
    {
      "id": 1,
      "nombre": "María Guadalupe Sánchez",
      "oficio": "Alfarería",
      "comunidad": "Rancho El Llanito",
      "años_experiencia": 25,
      "activo": true
    }
  ],
  "total": 1
}
```

### `POST /api/artesanos/`

Crea un nuevo artesano.

**Cuerpo de la petición:**
```json
{
  "nombre": "Juan Pérez",
  "oficio": "Carpintero",
  "comunidad": "Centro",
  "años_experiencia": 10
}
```

**Campos:**
- `nombre` (requerido): Nombre completo
- `oficio` (requerido): Oficio o especialidad
- `comunidad` (opcional): Comunidad de origen
- `años_experiencia` (opcional): Años de experiencia

**Respuesta exitosa (201 Created):**
```json
{
  "success": true,
  "message": "Artesano creado exitosamente",
  "data": {
    "id": 4,
    "nombre": "Juan Pérez",
    "oficio": "Carpintero",
    "comunidad": "Centro",
    "años_experiencia": 10,
    "activo": true
  }
}
```

**Errores comunes:**
- `400 Bad Request`: Datos inválidos o faltantes
- `409 Conflict`: Artesano duplicado
- `422 Unprocessable Entity`: Violación de reglas de negocio

### `GET /api/artesanos/{id}`

Obtiene un artesano específico.

**Respuesta exitosa (200 OK):**
```json
{
  "success": true,
  "data": {
    "id": 1,
    "nombre": "María Guadalupe Sánchez",
    "oficio": "Alfarería",
    "comunidad": "Rancho El Llanito",
    "años_experiencia": 25,
    "activo": true
  }
}
```

**Error:**
- `404 Not Found`: Artesano no existe

### `PATCH /api/artesanos/{id}`

Actualiza parcialmente un artesano.

**Cuerpo:** Solo campos a actualizar
```json
{
  "años_experiencia": 26
}
```

**Respuesta exitosa (200 OK):**
```json
{
  "success": true,
  "message": "Artesano actualizado parcialmente",
  "data": { ... }
}
```

### `PUT /api/artesanos/{id}`

Reemplaza completamente un artesano. Requiere todos los campos.

### `DELETE /api/artesanos/{id}`

Elimina un artesano.

**Respuesta exitosa:** `204 No Content` (sin cuerpo)

**Error:**
- `404 Not Found`: Artesano no existe
