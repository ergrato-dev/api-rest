# 📚 CONCEPTOS: REST y APIs

## ¿Qué es una API REST?

### Definición Simple

Una **API REST** es un conjunto de reglas para que aplicaciones se comuniquen a través de internet usando **HTTP** (el protocolo que usa tu navegador).

**Analogía**:

- Una **API** es un **camarero en un restaurante**
  - Cliente: "Quiero un café"
  - Camarero: "OK, espera... 1 café"
  - Cliente: Recibe café

- Un **API REST** es ese camarero siguiendo reglas específicas
  - Gran orden debe ser clara
  - Cliente espera respuesta
  - Hay órdenes para crear, leer, actualizar, eliminar

---

## Conceptos Clave

### 1. HTTP - HyperText Transfer Protocol

**QUÉ**: Protocolo para comunicación cliente-servidor en internet.

**MÉTODOS HTTP principales**:

| Método     | Acción           | Ejemplo                       |
| ---------- | ---------------- | ----------------------------- |
| **GET**    | Obtener datos    | Leer lista de estudiantes     |
| **POST**   | Crear datos      | Registrar nuevo estudiante    |
| **PUT**    | Actualizar datos | Cambiar nombre del estudiante |
| **DELETE** | Eliminar datos   | Borrar estudiante             |

**PARA QUÉ**:

- GET: No modifica nada, solo lectura
- POST: Crea nuevo recurso
- PUT: Reemplaza recurso existente
- DELETE: Elimina recurso

### 2. REST - Representational State Transfer

**QUÉ**: Estilo arquitectónico para diseñar APIs.

**PRINCIPIOS REST**:

1. **Recursos** (nouns, no verbs)
   - ❌ `/crear_estudiante` (verbo)
   - ✅ `/estudiantes` (sustantivo/recurso)

2. **Métodos HTTP**
   - POST /estudiantes (crear)
   - GET /estudiantes (leer todos)
   - GET /estudiantes/1 (leer uno)
   - PUT /estudiantes/1 (actualizar)
   - DELETE /estudiantes/1 (eliminar)

3. **Estado en datos, no en URL**
   - URL solo identifica recurso
   - Estado (datos) viaja en JSON

4. **Respuestas estándar**
   - 200 OK: Éxito
   - 201 Created: Creado exitosamente
   - 400 Bad Request: Datos inválidos
   - 404 Not Found: Recurso no existe
   - 500 Server Error: Error del servidor

### 3. JSON - JavaScript Object Notation

**QUÉ**: Formato para transferir datos (texto estructurado).

**EJEMPLO**:

```json
{
  "id": 1,
  "nombre": "Juan Pérez",
  "email": "juan@ejemplo.com",
  "edad": 20
}
```

**TIPOS DE DATOS JSON**:

- string: "Juan" (entre comillas)
- number: 20 (sin comillas)
- boolean: true/false
- null: ningún valor
- array: [1, 2, 3]
- object: {...}

### 4. Status Codes HTTP

**QUÉ**: Números que indican el resultado de una petición.

**Categorías**:

- **2xx**: Éxito (200, 201, 204)
- **4xx**: Error del cliente (400, 404, 422)
- **5xx**: Error del servidor (500)

**CÓDIGOS COMUNES**:

| Código  | Significado          | Cuándo                      |
| ------- | -------------------- | --------------------------- |
| **200** | OK                   | Request exitoso             |
| **201** | Created              | Recurso creado exitosamente |
| **204** | No Content           | Eliminado, sin respuesta    |
| **400** | Bad Request          | Datos inválidos             |
| **404** | Not Found            | Recurso no existe           |
| **422** | Unprocessable Entity | Validación fallida          |
| **500** | Server Error         | Error interno del servidor  |

---

## FastAPI - El Framework

**QUÉ**: Framework Python moderno para construir APIs.

**POR QUÉ FASTAPI**:

1. ⚡ **Rápido**: Una de las más rápidas en Python
2. 📚 **Documentación automática**: Crea Swagger UI automáticamente
3. ✔️ **Validación automática**: Pydantic valida datos
4. 🐍 **Python moderno**: Usa type hints
5. 🚀 **Fácil de aprender**: Código limpio y directo

**CARACTERÍSTICAS**:

- Routing automático
- Validación con Pydantic
- Documentación interactiva
- Testing integrado
- CORS out-of-the-box

---

## SQLite - Base de Datos Ligera

**QUÉ**: Motor de BD simple, basado en archivos (no servidor).

**VENTAJAS PARA DESARROLLO**:

- ✅ No requiere instalación
- ✅ Un solo archivo (.db)
- ✅ Perfecto para testing
- ✅ Suficiente para aplicaciones pequeñas

**DESVENTAJAS**:

- ❌ No escala bien (no es producción)
- ❌ No maneja múltiples escrituras simultáneamente

---

## Separación de Capas (Arquitectura)

### Por qué separar código?

**Problema sin separación**:

```
main.py
├── Validación
├── Lógica de BD
├── HTTP
└── Muchas responsabilidades = código desordenado
```

**Solución con separación**:

```
main.py        ← Punto de entrada
routes.py      ← HTTP (qué endpoint)
schemas.py     ← Validación (qué datos)
crud.py        ← Lógica de BD (QUÉ operación)
models.py      ← Estructura de BD (tablas)
database.py    ← Configuración (conexión)
```

### Beneficios

| Aspecto           | Benefit                            |
| ----------------- | ---------------------------------- |
| **Testing**       | Pruebas unitarias fáciles          |
| **Mantenimiento** | Cambios localizados                |
| **Reutilización** | CRUD usado por múltiples endpoints |
| **Escalabilidad** | Fácil agregar nuevos recursos      |

---

## Flujo de un Request HTTP

```
1. Cliente hace request
   GET /estudiantes/1

2. FastAPI recibe en routes.py
   @app.get("/estudiantes/{id}")

3. Valida parámetros
   ¿Id es número? ✓

4. Inyecta dependencias
   db = get_db()

5. Ejecuta endpoint
   obtener_estudiante(1, db)

6. Endpoint llama crud
   db.query(Estudiante).filter(id=1).first()

7. SQLAlchemy ejecuta SQL
   SELECT * FROM estudiantes WHERE id=1

8. BD retorna datos
   {id: 1, nombre: "Juan", ...}

9. Endpoint retorna
   EstudianteResponseSchema

10. FastAPI serializa a JSON
    {"id": 1, "nombre": "Juan", ...}

11. HTTP retorna con status 200
    200 OK
    Content-Type: application/json
    Body: {...}

12. Cliente recibe JSON
```

---

## Tabla Comparativa: Métodos HTTP en esta API

```
┌─────────┬─────────────────────┬─────────────────────────┐
│ MÉTODO  │ ENDPOINT            │ ACCIÓN                  │
├─────────┼─────────────────────┼─────────────────────────┤
│ POST    │ /estudiantes        │ Crear nuevo             │
│ GET     │ /estudiantes        │ Listar todos            │
│ GET     │ /estudiantes/{id}   │ Obtener uno             │
│ PUT     │ /estudiantes/{id}   │ Actualizar              │
│ DELETE  │ /estudiantes/{id}   │ Eliminar                │
└─────────┴─────────────────────┴─────────────────────────┘
```

---

## Ejemplo Real: Crear Estudiante

### Cliente envía:

```bash
POST /estudiantes
Content-Type: application/json

{
  "nombre": "María García",
  "email": "maria@ejemplo.com",
  "edad": 21
}
```

### FastAPI procesa:

1. ✓ Recibe POST en /estudiantes
2. ✓ Valida schema EstudianteCreateSchema
3. ✓ Valida email (debe tener @)
4. ✓ Inyecta sesión BD
5. ✓ Llama crud.crear_estudiante()
6. ✓ Inserta en tabla estudiantes
7. ✓ Obtiene ID auto-generado (ej: 1)
8. ✓ Retorna datos completos

### API responde:

```json
201 Created
Content-Type: application/json

{
  "id": 1,
  "nombre": "María García",
  "email": "maria@ejemplo.com",
  "edad": 21,
  "fecha_creacion": "2024-03-12T10:30:45.123456"
}
```

---

## Recuerda

- **REST** = Estilo arquitectónico con recursos y métodos HTTP
- **API** = Interfaz para comunicación entre aplicaciones
- **FastAPI** = Framework para construir APIs REST fácilmente
- **SQLite** = BD simple basada en archivos
- **Separación de capas** = Código más mantenible y escalable

¡Ahora tienes los fundamentos para entender esta API! 🚀
