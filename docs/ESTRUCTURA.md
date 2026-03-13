# 🏗️ ESTRUCTURA: Arquitectura del Proyecto

## Overview Visual

```
REQUEST HTTP (Cliente)
        ↓
    main.py
        ↓
    routes.py ← ¿Qué endpoint?
        ↓
   schemas.py ← ¿Datos válidos?
        ↓
    crud.py ← ¿Qué operación?
        ↓
   models.py + database.py ← Acceso a datos
        ↓
    RESPONSE JSON (Cliente)
```

---

## Árbol de Archivos Explicado

```
api-rest-academia/
│
├── main.py
│   └── 🚀 Punto de entrada
│       - Crea instancia FastAPI
│       - Crea tablas en BD
│       - Registra rutas
│
├── requirements.txt
│   └── 📦 Dependencias (librerías)
│
├── estudiantes.db
│   └── 🗄️ Base de datos SQLite (se crea al ejecutar)
│
└── app/
    │
    ├── __init__.py
    │   └── Marca carpeta como paquete Python
    │
    ├── database.py
    │   └── 🔌 Configuración SQLite
    │       - engine: Conexión a BD
    │       - SessionLocal: Factory de sesiones
    │       - get_db(): Inyección de dependencias
    │
    ├── models.py
    │   └── 📊 Modelos SQLAlchemy (Tablas)
    │       - class Estudiante: Tabla "estudiantes"
    │           - id: Primary Key
    │           - nombre, email, edad: Columnas
    │           - fecha_creacion: Timestamp
    │
    ├── schemas.py
    │   └── 📋 Esquemas Pydantic (Validación)
    │       - EstudianteCreateSchema: Validar POST
    │       - EstudianteUpdateSchema: Validar PUT
    │       - EstudianteResponseSchema: Serializar respuesta
    │
    ├── crud.py
    │   └── ⚙️ Operaciones con BD
    │       - crear_estudiante(): INSERT
    │       - obtener_estudiantes(): SELECT *
    │       - obtener_estudiante_por_id(): SELECT WHERE id=?
    │       - actualizar_estudiante(): UPDATE
    │       - eliminar_estudiante(): DELETE
    │
    └── routes.py
        └── 🛣️ Endpoints HTTP
            - POST   /estudiantes → crear_estudiante()
            - GET    /estudiantes → obtener_estudiantes()
            - GET    /estudiantes/{id} → obtener_estudiante()
            - PUT    /estudiantes/{id} → actualizar_estudiante()
            - DELETE /estudiantes/{id} → eliminar_estudiante()

├── docs/
│   ├── CONCEPTOS.md
│   │   └── 📚 Guía teórica (REST, API, HTTP, etc)
│   │
│   └── ESTRUCTURA.md
│       └── 🏗️ Este archivo (cómo está organizado el código)
│
└── ejemplos/
    └── test_api.py
        └── 🧪 Ejemplos de uso (cómo hacer requests)
```

---

## Referencia Rápida: Qué Archivo Editar

| Necesito...                        | Editar archivo     |
| ---------------------------------- | ------------------ |
| Agregar nuevo endpoint (ruta HTTP) | `routes.py`        |
| Cambiar validación de datos        | `schemas.py`       |
| Agregar columna a tabla            | `models.py`        |
| Cambiar lógica de BD               | `crud.py`          |
| Cambiar conexión a BD              | `database.py`      |
| Agregar dependencia (librería)     | `requirements.txt` |

---

## Ciclo de Vida de un Request: Paso a Paso

### Ejemplo: `POST /estudiantes` (crear estudiante)

#### 1️⃣ Cliente hace request

```bash
POST /estudiantes
Content-Type: application/json

{
  "nombre": "Juan Pérez",
  "email": "juan@ejemplo.com",
  "edad": 20
}
```

#### 2️⃣ FastAPI recibe en `main.py`

- El servidor inicia en `main.py`
- FastAPI escucha en puerto 8000
- Detecta método POST en `/estudiantes`

#### 3️⃣ Busca endpoint en `routes.py`

```python
@router.post("/")  # POST /estudiantes
def crear_estudiante(estudiante: EstudianteCreateSchema, ...):
```

#### 4️⃣ Valida con `schemas.py`

- `EstudianteCreateSchema` define qué campos espera
- Validaciones:
  - ¿nombre tiene 1-100 caracteres? ✓
  - ¿email tiene formato válido? ✓
  - ¿edad está entre 1-120? ✓
- **Si válida**: continúa
- **Si no válida**: retorna error 422

#### 5️⃣ Inyecta dependencia (`database.py`)

```python
db: Session = Depends(get_db)
```

- `get_db()` crea nueva sesión SQLAlchemy
- Sesión aislada para este request

#### 6️⃣ Endpoint la `routes.py` ejecuta lógica

```python
def crear_estudiante(estudiante, db):
    # Validar email no existe
    existente = crud.obtener_estudiante_por_email(db, estudiante.email)
    if existente:
        raise HTTPException(...)  # Error 400

    # Crear
    return crud.crear_estudiante(db, estudiante)
```

#### 7️⃣ Llama `crud.py` - Lógica de datos

```python
def crear_estudiante(db, estudiante):
    db_estudiante = Estudiante(
        nombre=estudiante.nombre,
        email=estudiante.email,
        edad=estudiante.edad
    )
    db.add(db_estudiante)
    db.commit()
    db.refresh(db_estudiante)
    return db_estudiante
```

#### 8️⃣ Accede `models.py` + `database.py` - BD

- `models.py` define tabla (`class Estudiante`)
- `database.py` gestiona conexión
- SQLAlchemy traduce a SQL:

```sql
INSERT INTO estudiantes (nombre, email, edad, fecha_creacion)
VALUES ('Juan Pérez', 'juan@ejemplo.com', 20, NOW())
RETURNING id;
```

#### 9️⃣ BD retorna datos

```python
db_estudiante.id = 1  # Auto-generado
```

#### 🔟 Endpoint retorna respuesta

```python
return db_estudiante  # Instancia SQLAlchemy
```

#### 1️⃣1️⃣ Serializa con `schemas.py`

- `EstudianteResponseSchema` define estructura
- Convierte instancia SQLAlchemy a dict
- Serializa a JSON

#### 1️⃣2️⃣ Cliente recibe response

```json
201 Created
Content-Type: application/json

{
  "id": 1,
  "nombre": "Juan Pérez",
  "email": "juan@ejemplo.com",
  "edad": 20,
  "fecha_creacion": "2024-03-12T10:30:45.123456"
}
```

---

## Relaciones entre Módulos

```
┌─────────────────────────────────────────┐
│            main.py                      │
│  (Inicialización y configuración)       │
└──────────┬────────────────────────────┬─┘
           │                            │
           ↓                            ↓
    ┌──────────────┐           ┌──────────────┐
    │ database.py  │           │  routes.py   │
    │ (Conexión)   │           │ (Endpoints)  │
    └──────┬───────┘           └──────┬───────┘
           │                          │
           │                          ├─────────────┐
           │                          ↓             ↓
           │                   ┌──────────────┐ ┌──────────────┐
           │                   │ schemas.py   │ │  crud.py     │
           │                   │ (Validación) │ │ (Lógica)     │
           │                   └──────────────┘ └──────┬───────┘
           │                                           │
           └───────────────────────────────────────────┤
                                                       ↓
                                            ┌──────────────────┐
                                            │  models.py       │
                                            │  (Tablas ORM)    │
                                            └──────────────────┘
```

---

## Flujo Simplificado

```
REQUEST
  ↓
routes.py (¿Qué endpoint?)
  ↓
schemas.py (¿Datos válidos?)
  ↓
crud.py (¿Qué hacer en BD?)
  ↓
models.py (¿Estructura de datos?)
  ↓
database.py (¿Cómo conectar?)
  ↓
SQL EXECUTION
  ↓
RETURN RESPONSE
```

---

## Patrones Usados

### 1. Patrón CRUD

- **C**reate (POST)
- **R**ead (GET)
- **U**pdate (PUT)
- **D**elete (DELETE)

### 2. Inyección de Dependencias

```python
def mi_endpoint(db: Session = Depends(get_db)):
    # FastAPI proporciona db automáticamente
```

### 3. Separación de Capas

- HTTP layer (routes.py)
- Business logic (crud.py)
- Data layer (models.py, database.py)

### 4. Schema Pattern

- Input schema (CreateSchema)
- Output schema (ResponseSchema)
- Update schema (UpdateSchema)

---

## Cómo Extender el Proyecto

### Agregar nuevo recurso (ej: Cursos)

1. **Crear modelo** (`models.py`)

```python
class Curso(Base):
    __tablename__ = "cursos"
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
```

2. **Crear esquemas** (`schemas.py`)

```python
class CursoCreateSchema(BaseModel):
    nombre: str = Field(..., min_length=1, max_length=100)

class CursoResponseSchema(BaseModel):
    id: int
    nombre: str
```

3. **Crear CRUD** (`crud.py`)

```python
def crear_curso(db: Session, curso: CursoCreateSchema):
    db_curso = Curso(nombre=curso.nombre)
    db.add(db_curso)
    db.commit()
    db.refresh(db_curso)
    return db_curso
```

4. **Crear endpoints** (`routes.py`)

```python
cursos_router = APIRouter(prefix="/cursos", tags=["Cursos"])

@cursos_router.post("/")
def crear_curso(curso: CursoCreateSchema, db: Session = Depends(get_db)):
    return crud.crear_curso(db, curso)

app.include_router(cursos_router)
```

---

## Testing

Para probar esta API sin escribir código:

### Opción 1: Swagger UI (Recomendado)

1. Ejecuta: `uvicorn main:app --reload`
2. Abre: http://localhost:8000/docs
3. Prueba endpoints interactivamente

### Opción 2: Terminal (curl)

```bash
# Crear
curl -X POST "http://localhost:8000/estudiantes" \
  -H "Content-Type: application/json" \
  -d '{"nombre": "Juan", "email": "juan@test.com", "edad": 20}'

# Leer
curl "http://localhost:8000/estudiantes/1"

# Actualizar
curl -X PUT "http://localhost:8000/estudiantes/1" \
  -H "Content-Type: application/json" \
  -d '{"edad": 25}'

# Eliminar
curl -X DELETE "http://localhost:8000/estudiantes/1"
```

### Opción 3: Cliente HTTP (Insomnia, Postman)

- Importa endpoints en tu cliente favorito
- Prueba con interfaz gráfica

---

## Resumen

| Componente    | Responsabilidad            |
| ------------- | -------------------------- |
| `main.py`     | Inicializar app            |
| `routes.py`   | Endpoints HTTP             |
| `schemas.py`  | Validación / serialización |
| `crud.py`     | Lógica de datos            |
| `models.py`   | Definir tablas             |
| `database.py` | Configurar conexión        |

**La clave**: Cada módulo hace **una cosa bien**.
