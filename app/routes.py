"""
🛣️ MÓDULO: routes.py

**QUÉ**: Definición de endpoints HTTP (rutas de la API).

**PARA QUÉ**:
  - Exponer operaciones al cliente como URLs HTTP
  - Manejar validación
  - Retornar respuestas correctas

**IMPACTO**: Cliente puede hacer requests HTTP y recibir respuestas JSON.

---
ESTRUCTURA DE UN ENDPOINT:
  @app.METHOD("/ruta")
  def nombre_endpoint(parámetros):
      # Lógica
      return respuesta

  METHOD: GET, POST, PUT, DELETE, PATCH, etc.
  RUTA: /estudiantes, /estudiantes/{id}, etc.
  PARÁMETROS: Inyectados por FastAPI
  RESPUESTA: Se convierte a JSON automáticamente
"""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import EstudianteCreateSchema, EstudianteUpdateSchema, EstudianteResponseSchema
from app import crud


# 📦 Crear router (contenedor de rutas)
# PARA QUÉ: Organizar rutas por dominio (estudiantes, cursos, etc)
router = APIRouter(
    prefix="/estudiantes",  # Todas las rutas empiezan con /estudiantes
    tags=["Estudiantes"]    # En Swagger aparecen bajo "Estudiantes"
)


# ✨ CREATE: POST /estudiantes

@router.post(
    "/",
    response_model=EstudianteResponseSchema,
    status_code=status.HTTP_201_CREATED,
    summary="Crear nuevo estudiante",
    description="Crea un nuevo estudiante en la BD. Solo se requieren nombre y email."
)
def crear_estudiante(
    estudiante: EstudianteCreateSchema,
    db: Session = Depends(get_db)
) -> EstudianteResponseSchema:
    """
    ➕ ENDPOINT: POST /estudiantes

    **QUÉ**: Crea un nuevo estudiante.

    **PARA QUÉ**: Cliente envía datos JSON, API los valida e inserta en BD.

    **CÓMO FUNCIONA**:
      1. FastAPI valida datos con EstudianteCreateSchema
      2. Si hay error (email sin @), retorna 422 Unprocessable Entity
      3. Si válido, llama función crear_estudiante() de crud.py
      4. Retorna datos del nuevo estudiante con ID asignado

    **PARÁMETROS**:
      - estudiante: Datos JSON en el body del request
      - db: Sesión de BD (inyectada automáticamente)

    **VALIDACIONES**:
      - nombre: Requerido, 1-100 caracteres
      - email: Requerido, formato email válido
      - edad: Opcional, 1-120 años

    **EJEMPLOS DE REQUEST**:

    ✅ VÁLIDO:
    {
        "nombre": "María García",
        "email": "maria@ejemplo.com",
        "edad": 21
    }

    ❌ INVÁLIDO (falta nombre):
    {
        "email": "maria@ejemplo.com",
        "edad": 21
    }

    ❌ INVÁLIDO (email malformado):
    {
        "nombre": "María García",
        "email": "maria-sin-arroba",
        "edad": 21
    }

    **RESPUESTA (201 Created)**:
    {
        "id": 1,
        "nombre": "María García",
        "email": "maria@ejemplo.com",
        "edad": 21,
        "fecha_creacion": "2024-03-12T10:30:45.123456"
    }
    """

    # Buscar si el email ya existe
    db_estudiante_existente = crud.obtener_estudiante_por_email(db, email=estudiante.email)

    if db_estudiante_existente:
        # Email ya existe: error 400 Bad Request
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Email {estudiante.email} ya está registrado"
        )

    # Crear estudiante
    db_estudiante = crud.crear_estudiante(db=db, estudiante=estudiante)

    # Retornar respuesta (se convierte a JSON automáticamente)
    return db_estudiante


# 📖 READ: GET /estudiantes

@router.get(
    "/",
    response_model=list[EstudianteResponseSchema],
    summary="Obtener lista de estudiantes",
    description="Obtiene todos los estudiantes con paginación."
)
def obtener_estudiantes(
    skip: int = Query(0, ge=0, description="Registros a saltar (paginación)"),
    limit: int = Query(10, ge=1, le=100, description="Máximo de registros a retornar"),
    db: Session = Depends(get_db)
) -> list[EstudianteResponseSchema]:
    """
    📚 ENDPOINT: GET /estudiantes

    **QUÉ**: Obtiene lista de todos los estudiantes.

    **PARÁMETROS DE QUERY**:
      - skip: Cuántos registros saltar (para paginación)
      - limit: Máximo de registros a retornar (máximo 100)

    **EJEMPLOS DE REQUEST**:

      GET /estudiantes
      → Retorna primeros 10 estudiantes

      GET /estudiantes?skip=0&limit=5
      → Retorna primeros 5 estudiantes

      GET /estudiantes?skip=10&limit=5
      → Retorna estudiantes 10-15 (página 2 de 5 por página)

    **RESPUESTA (200 OK)**:
    [
        {
            "id": 1,
            "nombre": "Juan Pérez",
            "email": "juan@ejemplo.com",
            "edad": 20,
            "fecha_creacion": "2024-03-12T10:00:00"
        },
        {
            "id": 2,
            "nombre": "María García",
            "email": "maria@ejemplo.com",
            "edad": 21,
            "fecha_creacion": "2024-03-12T10:30:00"
        }
    ]
    """

    estudiantes = crud.obtener_estudiantes(db, skip=skip, limit=limit)
    return estudiantes


# 📖 READ: GET /estudiantes/{id}

@router.get(
    "/{estudiante_id}",
    response_model=EstudianteResponseSchema,
    summary="Obtener estudiante por ID",
    description="Retorna un estudiante específico por su ID."
)
def obtener_estudiante(
    estudiante_id: int,
    db: Session = Depends(get_db)
) -> EstudianteResponseSchema:
    """
    🔍 ENDPOINT: GET /estudiantes/{id}

    **QUÉ**: Obtiene un estudiante específico.

    **PARÁMETRO**:
      - estudiante_id: ID del estudiante a obtener (en la URL)

    **EJEMPLOS DE REQUEST**:
      GET /estudiantes/1   → Retorna estudiante con id=1
      GET /estudiantes/999 → Retorna error 404 (no existe)

    **RESPUESTAS**:
      200 OK si existe
      404 Not Found si no existe
    """

    db_estudiante = crud.obtener_estudiante_por_id(db, estudiante_id=estudiante_id)

    if not db_estudiante:
        # Estudiante no encontrado
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Estudiante con ID {estudiante_id} no encontrado"
        )

    return db_estudiante


# ✏️ UPDATE: PUT /estudiantes/{id}

@router.put(
    "/{estudiante_id}",
    response_model=EstudianteResponseSchema,
    summary="Actualizar estudiante",
    description="Actualiza datos de un estudiante existente."
)
def actualizar_estudiante(
    estudiante_id: int,
    estudiante_update: EstudianteUpdateSchema,
    db: Session = Depends(get_db)
) -> EstudianteResponseSchema:
    """
    ✏️ ENDPOINT: PUT /estudiantes/{id}

    **QUÉ**: Actualiza datos de un estudiante.

    **PARÁMETROS**:
      - estudiante_id: ID del estudiante a actualizar
      - estudiante_update: Datos a actualizar (en body del request)

    **IMPORTANTE**: Solo actualiza campos que envía el cliente.

    **EJEMPLOS DE REQUEST**:

      PUT /estudiantes/1
      {
          "edad": 25
      }
      → Actualiza solo la edad, mantiene nombre y email

      PUT /estudiantes/1
      {
          "nombre": "Juan Carlos Pérez",
          "edad": 25
      }
      → Actualiza nombre y edad

    **VALIDACIONES**:
      - El estudiante debe existir (si no, error 404)
      - Si se actualiza email, debe ser único en BD

    **RESPUESTA (200 OK)**:
    {
        "id": 1,
        "nombre": "Juan Carlos Pérez",
        "email": "juan@ejemplo.com",
        "edad": 25,
        "fecha_creacion": "2024-03-12T10:00:00"
    }
    """

    # Verificar que existe
    db_estudiante = crud.obtener_estudiante_por_id(db, estudiante_id=estudiante_id)

    if not db_estudiante:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Estudiante con ID {estudiante_id} no encontrado"
        )

    # Si se intenta actualizar email, validar que sea único
    if estudiante_update.email and estudiante_update.email != db_estudiante.email:
        # Email cambió, validar que no exista
        existente = crud.obtener_estudiante_por_email(db, email=estudiante_update.email)
        if existente:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Email {estudiante_update.email} ya está registrado"
            )

    # Actualizar
    db_estudiante_actualizado = crud.actualizar_estudiante(
        db=db,
        estudiante_id=estudiante_id,
        estudiante_update=estudiante_update
    )

    return db_estudiante_actualizado


# 🗑️ DELETE: DELETE /estudiantes/{id}

@router.delete(
    "/{estudiante_id}",
    response_model=EstudianteResponseSchema,
    status_code=status.HTTP_200_OK,
    summary="Eliminar estudiante",
    description="Elimina un estudiante de la BD. ⚠️ Esta acción no se puede deshacer."
)
def eliminar_estudiante(
    estudiante_id: int,
    db: Session = Depends(get_db)
) -> EstudianteResponseSchema:
    """
    ❌ ENDPOINT: DELETE /estudiantes/{id}

    **QUÉ**: Elimina un estudiante.

    **⚠️ ADVERTENCIA**: Esta operación no se puede deshacer.

    **PARÁMETRO**:
      - estudiante_id: ID del estudiante a eliminar

    **EJEMPLO DE REQUEST**:
      DELETE /estudiantes/1   → Elimina estudiante con id=1

    **RESPUESTAS**:
      200 OK: Retorna datos del estudiante eliminado (confirmación)
      404 Not Found: Si el estudiante no existe

    RESPUESTA:
    {
        "id": 1,
        "nombre": "Juan Pérez",
        "email": "juan@ejemplo.com",
        "edad": 20,
        "fecha_creacion": "2024-03-12T10:00:00"
    }
    """

    # Verificar que existe
    db_estudiante = crud.obtener_estudiante_por_id(db, estudiante_id=estudiante_id)

    if not db_estudiante:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Estudiante con ID {estudiante_id} no encontrado"
        )

    # Eliminar
    crud.eliminar_estudiante(db=db, estudiante_id=estudiante_id)

    return db_estudiante
