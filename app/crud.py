"""
⚙️ MÓDULO: crud.py

**QUÉ**: Operaciones CRUD (Create, Read, Update, Delete) con la BD.

**PARA QUÉ**:
  - Centralizar lógica de acceso a datos
  - Reutilizar en múltiples endpoints
  - Facilitar testing

**IMPACTO**: Si necesitas cambiar cómo se obtienen datos,
  cambias aquí una vez en lugar de en varios endpoints.

---
NOTA SOBRE SEPARACIÓN:
  - routes.py: ¿Qué endpoint HTTP se llamó?
  - crud.py: ¿Qué operación en BD?
  - models.py: ¿Cómo se ve la tabla?

Esto es ARQUITECTURA EN CAPAS (layered architecture).
"""

from sqlalchemy.orm import Session
from app.models import Estudiante
from app.schemas import EstudianteCreateSchema, EstudianteUpdateSchema


# ✨ CREATE (C en CRUD)

def crear_estudiante(db: Session, estudiante: EstudianteCreateSchema) -> Estudiante:
    """
    ➕ FUNCIÓN: crear_estudiante()

    **QUÉ**: Inserta un nuevo estudiante en la BD.

    **PARA QUÉ**: Cuando el cliente hace POST /estudiantes con datos válidos.

    **IMPACTO**: Nuevo estudiante guardado en BD.

    PARÁMETROS:
      - db (Session): Conexión a BD (inyectada por FastAPI)
      - estudiante (EstudianteCreateSchema): Datos validados del cliente

    RETORNA:
      - Estudiante: Objeto SQLAlchemy con el estudiante creado (con ID asignado)

    PROCESO:
      1. Crear instancia de modelo Estudiante con datos del schema
      2. Añadir a sesión con db.add()
      3. Confirmar cambios con db.commit()
      4. Refrescar para obtener ID auto-generado
      5. Retornar estudiante

    ANALOGÍA:
      - db.add() = poner papel en la bandeja
      - db.commit() = enviar todo al correo
      - db.refresh() = esperar respuesta con código de tracking
    """

    # Crear instancia de modelo (todavía no está en BD)
    db_estudiante = Estudiante(
        nombre=estudiante.nombre,
        email=estudiante.email,
        edad=estudiante.edad
    )

    # Añadir a sesión (prepara para guardar)
    db.add(db_estudiante)

    # Commit: confirmar cambios en BD
    # NOTA: Sin commit(), los cambios se pierden
    db.commit()

    # Refresh: recargar desde BD para obtener ID asignado
    # PARA QUÉ: db_estudiante.id ahora tiene valor correcto
    db.refresh(db_estudiante)

    return db_estudiante


# 📖 READ (R en CRUD)

def obtener_estudiantes(db: Session, skip: int = 0, limit: int = 10) -> list[Estudiante]:
    """
    📚 FUNCIÓN: obtener_estudiantes()

    **QUÉ**: Obtiene lista de todos los estudiantes con paginación.

    **PARA QUÉ**: Cuando el cliente hace GET /estudiantes

    **IMPACTO**: No cargar 1 millón de registros en memoria (paginación eficiente).

    PARÁMETROS:
      - db: Conexión a BD
      - skip (int): Cuántos registros saltar (default: 0 = empezar desde el primero)
      - limit (int): Cuántos registros retornar (default: 10)

    RETORNA:
      - list[Estudiante]: Lista de estudiantes

    EJEMPLO:
      # Obtener estudiantes 0-10
      obtener_estudiantes(db, skip=0, limit=10)

      # Obtener estudiantes 10-20 (página 2)
      obtener_estudiantes(db, skip=10, limit=10)

    QUERY SQL EQUIVALENTE:
      SELECT * FROM estudiantes LIMIT 10 OFFSET 0;
    """

    return db.query(Estudiante).offset(skip).limit(limit).all()
    # QUERY BUILDER DE SQLALCHEMY:
    # - db.query(Estudiante) = SELECT * FROM estudiantes
    # - .offset(skip) = OFFSET {skip} (saltar primeros registros)
    # - .limit(limit) = LIMIT {limit} (máximo de registros)
    # - .all() = ejecutar y retornar todos los resultados


def obtener_estudiante_por_id(db: Session, estudiante_id: int) -> Estudiante | None:
    """
    🔍 FUNCIÓN: obtener_estudiante_por_id()

    **QUÉ**: Obtiene un estudiante específico por su ID.

    **PARA QUÉ**: GET /estudiantes/{id}

    **RETORNA**:
      - Estudiante si existe
      - None si no existe

    NOTA: El endpoint debe retornar error 404 si retorna None
      (lo hace el endpoint, no esta función).
    """

    return db.query(Estudiante).filter(Estudiante.id == estudiante_id).first()
    # - .filter(Estudiante.id == estudiante_id) = WHERE id = ?
    # - .first() = retornar primer resultado o None si no hay


def obtener_estudiante_por_email(db: Session, email: str) -> Estudiante | None:
    """
    🔍 FUNCIÓN: obtener_estudiante_por_email()

    **PARA QUÉ**: Búsqueda por email (útil para validar email único).
    """

    return db.query(Estudiante).filter(Estudiante.email == email).first()


# ✏️ UPDATE (U en CRUD)

def actualizar_estudiante(
    db: Session,
    estudiante_id: int,
    estudiante_update: EstudianteUpdateSchema
) -> Estudiante | None:
    """
    🔄 FUNCIÓN: actualizar_estudiante()

    **QUÉ**: Actualiza datos de un estudiante existente.

    **PARA QUÉ**: PUT /estudiantes/{id}

    **IMPACTO**: Solo se actualizan campos qu fueron proporcionados.

    PROCESO:
      1. Obtener estudiante actual
      2. Si no existe, retornar None
      3. Actualizar solo campos que no son None
      4. Confirmar cambios
      5. Retornar estudiante actualizado

    EJEMPLO:
      # Datos de entrada (puede ser incompleto)
      EstudianteUpdateSchema(nombre="Juan Nuevo", email=None, edad=None)

      # Resultado: solo se actualiza nombre, email y edad se mantienen
    """

    # Obtener estudiante actual
    db_estudiante = db.query(Estudiante).filter(Estudiante.id == estudiante_id).first()

    if not db_estudiante:
        return None

    # Actualizar solo campos que fueron proporcionados (no None)
    update_data = estudiante_update.model_dump(exclude_unset=True)
    # model_dump(exclude_unset=True) retorna solo campos que el cliente envió

    for field, value in update_data.items():
        setattr(db_estudiante, field, value)
        # setattr() = equivalente a db_estudiante.nombre = "..."

    # Confirmar cambios
    db.commit()

    # Refrescar para obtener valores actualizados de BD
    db.refresh(db_estudiante)

    return db_estudiante


# 🗑️ DELETE (D en CRUD)

def eliminar_estudiante(db: Session, estudiante_id: int) -> Estudiante | None:
    """
    ❌ FUNCIÓN: eliminar_estudiante()

    **QUÉ**: Elimina un estudiante de la BD.

    **PARA QUÉ**: DELETE /estudiantes/{id}

    **IMPORTANTE**: Esta es una operación destructiva (no se puede deshacer).

    RETORNA:
      - Estudiante eliminado (para confirmación)
      - None si no existe

    PROCESO:
      1. Obtener estudiante
      2. Si existe, eliminarlo y confirmar
      3. Retornar para confirmación
    """

    db_estudiante = db.query(Estudiante).filter(Estudiante.id == estudiante_id).first()

    if not db_estudiante:
        return None

    # Eliminar de sesión
    db.delete(db_estudiante)

    # Confirmar eliminación
    db.commit()

    return db_estudiante
