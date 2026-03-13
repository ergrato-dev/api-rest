"""
📋 MÓDULO: schemas.py

**QUÉ**: Esquemas Pydantic para validación de datos HTTP.

**PARA QUÉ**:
  - Validar que los datos del cliente sean correctos
  - Documentar automáticamente en Swagger
  - Serializar respuestas a JSON
  - Asegurar tipos de datos

**IMPACTO**: Si un cliente envía email sin formato correcto,
  FastAPI rechaza el request automáticamente.

---
DIFERENCIA IMPORTANTE:
  - Model (SQLAlchemy): Representa tabla en BD
  - Schema (Pydantic): Valida datos del cliente/respuesta

Analogía:
  - Model = plano de una casa (estructura física)
  - Schema = formulario para comprar la casa (validación de datos)
"""

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


class EstudianteCreateSchema(BaseModel):
    """
    📝 SCHEMA: EstudianteCreateSchema

    **PARA QUÉ**: Validar datos cuando el cliente CREA un estudiante.

    ATRIBUTOS:
      - nombre: String, 1-100 caracteres obligatorio
      - email: Email válido, obligatorio
      - edad: Integer opcional, entre 1-120

    EJEMPLO DE REQUEST VÁLIDO:
      {
        "nombre": "Juan Pérez",
        "email": "juan@ejemplo.com",
        "edad": 20
      }

    EJEMPLO DE REQUEST INVÁLIDO (será rechazado):
      {
        "nombre": "",  # ❌ Vacío
        "email": "no-es-email",  # ❌ Formato inválido
        "edad": -5  # ❌ Edad negativa
      }
    """

    nombre: str = Field(
        ...,  # ... = obligatorio
        min_length=1,
        max_length=100,
        description="Nombre completo del estudiante"
    )
    # PARA QUÉ: min_length asegura que no sea string vacío

    email: EmailStr = Field(
        ...,
        description="Email válido del estudiante"
    )
    # NOTA: EmailStr valida automáticamente formato de email
    # PARA QUÉ: Evitar emails malformados en la BD

    edad: Optional[int] = Field(
        default=None,
        ge=1,           # greater than or equal (≥)
        le=120,         # less than or equal (≤)
        description="Edad del estudiante (opcional)"
    )
    # PARA QUÉ: ge/le validan rango
    # IMPACTO: Imposible registrar edad de -5 o 150


class EstudianteUpdateSchema(BaseModel):
    """
    ✏️ SCHEMA: EstudianteUpdateSchema

    **PARA QUÉ**: Validar datos cuando el cliente ACTUALIZA un estudiante.

    DIFERENCIA con CreateSchema:
      - Todos los campos son OPCIONALES (puede actualizar solo el nombre)
      - No validamos email duplicado aquí (lo hace CRUD)

    EJEMPLO DE REQUEST:
      {
        "nombre": "Juan Pedro Pérez"  # Solo actualizamos nombre
      }
    Los otros campos se ignoran o usan valores anteriores.
    """

    nombre: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100,
        description="Nombre completo (opcional)"
    )

    email: Optional[EmailStr] = Field(
        default=None,
        description="Email válido (opcional)"
    )

    edad: Optional[int] = Field(
        default=None,
        ge=1,
        le=120,
        description="Edad del estudiante (opcional)"
    )


class EstudianteResponseSchema(BaseModel):
    """
    📤 SCHEMA: EstudianteResponseSchema

    **PARA QUÉ**: Definir qué datos devuelve la API al cliente.

    INCLUYE: Datos de respuesta + metadatos (id, fecha_creacion)

    **IMPACTO**: Swagger muestra automáticamente este esquema
      en el endpoint GET /estudiantes.

    EJEMPLO DE RESPONSE:
      {
        "id": 1,
        "nombre": "Juan Pérez",
        "email": "juan@ejemplo.com",
        "edad": 20,
        "fecha_creacion": "2024-03-12T10:30:45.123456"
      }
    """

    id: int = Field(..., description="ID único del estudiante")
    nombre: str = Field(..., description="Nombre del estudiante")
    email: str = Field(..., description="Email del estudiante")
    edad: Optional[int] = Field(None, description="Edad del estudiante")
    fecha_creacion: datetime = Field(..., description="Cuándo se creó el registro")

    # Config: Pydantic puede leer desde ORM (SQLAlchemy)
    class Config:
        from_attributes = True
        # PARA QUÉ: Permite convertir instancias de Estudiante (SQLAlchemy)
        # a dicts que Pydantic serializa a JSON
