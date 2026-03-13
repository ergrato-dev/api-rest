"""
📊 MÓDULO: models.py

**QUÉ**: Definición de modelos SQLAlchemy (representan tablas en BD).

**PARA QUÉ**: Transformar tablas SQL en clases Python que facilitam
  acceso y manipulación de datos.

**IMPACTO**: Código más limpio, menos SQL directo, mejor mantenimiento.

---
DIFERENCIA IMPORTANTE:
  - models.py: Define tablas en BD (SQLAlchemy ORM)
  - schemas.py: Define validación de datos (Pydantic)

Ejemplo:
  - Estudiante (model) = tabla en BD con columnas
  - EstudianteSchema (schema) = validación del JSON que envía el cliente
"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base
from datetime import datetime
from app.database import Base


class Estudiante(Base):
    """
    🏫 MODELO: Estudiante

    **QUÉ**: Representa la tabla 'estudiantes' en la BD.

    **PARA QUÉ**: SQLAlchemy usa esta clase para:
      - Crear la tabla automáticamente
      - Serializar/deserializar datos
      - Validar tipos

    **IMPACTO**: Cuando ejecutamos la app, se crea la tabla si no existe.

    ATRIBUTOS:
      - id: Identificador único (clave primaria)
      - nombre: Nombre del estudiante
      - email: Correo electrónico (único)
      - edad: Edad del estudiante
      - fecha_creacion: Cuándo se registró
    """

    # __tablename__: Nombre de la tabla en la BD
    __tablename__ = "estudiantes"

    # 🔑 COLUMNAS DE LA TABLA

    id = Column(
        Integer,
        primary_key=True,  # Clave primaria (identificador único)
        index=True         # Indexado para búsquedas rápidas
    )
    # QUÉ: primary_key=True significa que no puede haber dos estudiantes con mismo id
    # PARA QUÉ: Garantizar unicidad e identificar registros
    # IMPACTO: Búsquedas por ID son muy rápidas

    nombre = Column(
        String(100),       # Máximo 100 caracteres
        nullable=False     # No puede ser NULL (obligatorio)
    )
    # PARA QUÉ: nullable=False asegura que todo estudiante tiene nombre

    email = Column(
        String(120),
        unique=True,       # No hay dos estudiantes con mismo email
        nullable=False,
        index=True         # Indexado para búsquedas por email rápidas
    )

    edad = Column(
        Integer,
        nullable=True      # Es opcional (puede ser NULL)
    )

    fecha_creacion = Column(
        DateTime,
        default=datetime.utcnow  # Fecha/hora actual al crear registro
    )
    # PARA QUÉ: Saber cuándo se registró el estudiante

    def __repr__(self):
        """Representación en texto del objeto (para debugging)."""
        return f"<Estudiante(id={self.id}, nombre={self.nombre}, email={self.email})>"
