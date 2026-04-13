# Workshops API - API de Gestión de Talleres

Una API RESTful construida con Flask para gestionar talleres de formación profesional. La aplicación permite a los administradores crear, modificar y eliminar talleres, mientras que los estudiantes pueden registrarse en los talleres disponibles.

## Características

- Gestión completa de talleres (CRUD)
- Sistema de autenticación con JWT
- Control de acceso basado en roles (administradores y estudiantes)
- Inscripción de estudiantes en talleres
- Base de datos PostgreSQL
- Pruebas unitarias con pytest

## Requisitos

- Python 3.8+
- PostgreSQL
- pip


## Instalación detallada

### 1. Clonar el repositorio

```bash
cd workshops_api
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 3. Activar el entorno virtual

**En Windows (PowerShell):**
```bash
.\.venv\Scripts\Activate
```


### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar la base de datos

Asegúrate de que PostgreSQL esté ejecutándose con las siguientes credenciales:
- **Host:** localhost
- **User:** db
- **Password:** admin123
- **Database:** workshops_db

Si necesitas crear la base de datos:

```sql
CREATE DATABASE workshops_db;
```

### 6. Ejecutar la aplicación

```bash
python run.py
```

La API estará disponible en: `http://localhost:5000`

## Autenticación

### Usuarios de prueba

| Usuario | Contraseña | Rol |
|---------|-----------|-----|
| admin | admin123 | Administrador |



## Endpoints

### 1. Obtener todos los talleres

**Endpoint:** `GET /workshops`

**Descripción:** Obtiene la lista con todos los talleres programados.

**Headers:** Ninguno requerido

**Response (200):**
```json
[
    {
        "id": 1,
        "name": "Python Avanzado",
        "description": "Aprende conceptos avanzados de Python",
        "date": "2026-05-15",
        "time": "14:00:00",
        "location": "Sala 101",
        "category": "tecnología",
        "created_at": "2026-04-12T10:30:00",
        "updated_at": "2026-04-12T10:30:00",
        "total_registrations": 5
    },
    {
        "id": 2,
        "name": "Emprendimiento Digital",
        "description": "Crea tu negocio online",
        "date": "2026-07-20",
        "time": "15:00:00",
        "location": "Auditorio Principal",
        "category": "emprendimiento",
        "created_at": "2026-04-12T11:00:00",
        "updated_at": "2026-04-12T11:00:00",
        "total_registrations": 0
    }
]
```

---

### 2. Obtener detalles de un taller específico

**Endpoint:** `GET /workshops/{id}`

**Descripción:** Obtiene la información detallada de un taller específico incluyendo sus inscripciones.

**Headers:** Ninguno requerido

**Path Parameters:**
- `id` (integer, required): ID del taller

**Response (200):**
```json
{
    "id": 1,
    "name": "Python Avanzado",
    "description": "Aprende conceptos avanzados de Python",
    "date": "2026-05-15",
    "time": "14:00:00",
    "location": "Sala 101",
    "category": "tecnología",
    "created_at": "2026-04-12T10:30:00",
    "updated_at": "2026-04-12T10:30:00",
    "total_registrations": 2,
    "registrations": [
        {
            "id": 1,
            "workshop_id": 1,
            "student_name": "Juan Pérez",
            "student_email": "juan@example.com",
            "student_phone": "123456789",
            "registered_at": "2026-04-12T14:22:00"
        },
        {
            "id": 2,
            "workshop_id": 1,
            "student_name": "María García",
            "student_email": "maria@example.com",
            "student_phone": "987654321",
            "registered_at": "2026-04-12T14:30:00"
        }
    ]
}
```

**Response (404):**
```json
{
    "error": "Taller no encontrado"
}
```

---

### 3. Crear un nuevo taller

**Endpoint:** `POST /workshops`

**Descripción:** Crea un nuevo taller. **Solo administradores pueden crear talleres.**

**Headers:**
```
Authorization:  {admin_token}
```

**Request Body:**
```json
{
    "name": "JavaScript Moderno",
    "description": "Aprende JavaScript ES6+ y frameworks modernos",
    "date": "2026-06-01",
    "time": "10:00",
    "location": "Sala 102",
    "category": "tecnología"
}
```

**Response (201):**
```json
{
    "message": "Taller creado exitosamente",
    "workshop": {
        "id": 3,
        "name": "JavaScript Moderno",
        "description": "Aprende JavaScript ES6+ y frameworks modernos",
        "date": "2026-06-01",
        "time": "10:00:00",
        "location": "Sala 102",
        "category": "tecnología",
        "created_at": "2026-04-12T12:00:00",
        "updated_at": "2026-04-12T12:00:00",
        "total_registrations": 0
    }
}
```

**Response (400):**
```json
{
    "error": "Campo requerido: name"
}
```

**Response (403):**
```json
{
    "error": "Solo administradores pueden acceder"
}
```

**Response (401):**
```json
{
    "msg": "Missing Authorization Header"
}
```

---

### 4. Actualizar un taller

**Endpoint:** `PUT /workshops/{id}`

**Descripción:** Modifica los detalles de un taller existente. **Solo administradores pueden actualizar talleres.**

**Headers:**
```
Authorization: {admin_token}
```

**Path Parameters:**
- `id` (integer, required): ID del taller

**Request Body:**
```json
{
    "name": "Python Avanzado - Nivel 2",
    "description": "Conceptos avanzados y librerías especializadas",
    "date": "2026-05-20",
    "location": "Sala 103"
}
```

**Response (200):**
```json
{
    "message": "Taller actualizado exitosamente",
    "workshop": {
        "id": 1,
        "name": "Python Avanzado - Nivel 2",
        "description": "Conceptos avanzados y librerías especializadas",
        "date": "2026-05-20",
        "time": "14:00:00",
        "location": "Sala 103",
        "category": "tecnología",
        "created_at": "2026-04-12T10:30:00",
        "updated_at": "2026-04-12T12:15:00",
        "total_registrations": 5
    }
}
```

**Response (404):**
```json
{
    "error": "Taller no encontrado"
}
```

---

### 5. Eliminar un taller

**Endpoint:** `DELETE /workshops/{id}`

**Descripción:** Elimina un taller y todas sus inscripciones. **Solo administradores pueden eliminar talleres.**

**Headers:**
```
Authorization: {admin_token}
```

**Path Parameters:**
- `id` (integer, required): ID del taller

**Response (200):**
```json
{
    "message": "Taller eliminado exitosamente"
}
```

**Response (404):**
```json
{
    "error": "Taller no encontrado"
}
```

---

### 6. Registrarse en un taller

**Endpoint:** `POST /workshops/{id}/register`

**Descripción:** Permite que un estudiante se registre en un taller disponible.

**Headers:** Ninguno requerido

**Path Parameters:**
- `id` (integer, required): ID del taller

**Request Body:**
```json
{
    "student_name": "Carlos López",
    "student_email": "carlos@example.com",
    "student_phone": "555123456"
}
```

**Response (201):**
```json
{
    "message": "Inscripción realizada exitosamente",
    "registration": {
        "id": 3,
        "workshop_id": 1,
        "student_name": "Carlos López",
        "student_email": "carlos@example.com",
        "student_phone": "555123456",
        "registered_at": "2026-04-12T15:45:00"
    }
}
```

**Response (400):**
```json
{
    "error": "Campo requerido: student_email"
}
```

**Response (404):**
```json
{
    "error": "Taller no encontrado"
}
```

**Response (409):**
```json
{
    "error": "El estudiante ya está registrado en este taller"
}
```

---

### 7. Obtener inscripciones de un taller

**Endpoint:** `GET /workshops/{id}/registrations`

**Descripción:** Obtiene todas las inscripciones de un taller específico. **Solo administradores pueden acceder.**

**Headers:**
```
Authorization:  {admin_token}
```

**Path Parameters:**
- `id` (integer, required): ID del taller

**Response (200):**
```json
{
    "workshop_id": 1,
    "workshop_name": "Python Avanzado",
    "total_registrations": 2,
    "registrations": [
        {
            "id": 1,
            "workshop_id": 1,
            "student_name": "Juan Pérez",
            "student_email": "juan@example.com",
            "student_phone": "123456789",
            "registered_at": "2026-04-12T14:22:00"
        },
        {
            "id": 2,
            "workshop_id": 1,
            "student_name": "María García",
            "student_email": "maria@example.com",
            "student_phone": "987654321",
            "registered_at": "2026-04-12T14:30:00"
        }
    ]
}
```

---

### 8. Health Check

**Endpoint:** `GET /health`

**Descripción:** Verifica que la API está activa.

**Headers:** Ninguno requerido

**Response (200):**
```json
{
    "status": "API activa"
}
```

---

## Ejecución de pruebas

Para ejecutar las pruebas unitarias:

```bash
pytest tests/
```


Para ejecutar una prueba específica:

```bash
pytest tests/test_workshops.py::test_login_admin
```

### Pruebas incluidas

La suite de pruebas cubre:

- Obtención de talleres (lista y por ID)
- Creación de talleres (validación de campos, control de acceso)
- Actualización de talleres
- Eliminación de talleres
- Registro de estudiantes (validación, duplicados)
- Obtención de inscripciones
- Errores y validaciones

---

## Estructura del proyecto

```
workshops_api/
├── app/
│   ├── __init__.py          # Factory function de Flask
│   ├── config.py            # Configuración de la aplicación
│   ├── models.py            # Modelos de base de datos (Workshop, Registration)
│   ├── routes.py            # Endpoints de la API
├── tests/
│   ├── __init__.py
│   └── test_workshops.py    # Pruebas unitarias
├── run.py                   # Punto de entrada de la aplicación
├── requirements.txt         # Dependencias del proyecto
└── README.md                # Este archivo
```

---




**Creado:** Abril 2026
