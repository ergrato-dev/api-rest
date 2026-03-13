"""
🌱 SCRIPT: seed.py

**QUÉ**: Carga datos de prueba en la BD.

**PARA QUÉ**: Cuando abres por primera vez, la BD está vacía. Este script
  carga estudiantes de ejemplo para que puedas probar la API sin crear
  datos manualmente.

**IMPACTO**: La próxima vez que ejecutes la API, verás estudiantes
  en GET /estudiantes y en Swagger UI.

CÓMO USAR:
  python scripts/seed.py

NOTAS:
  - Limpia la tabla antes de cargar (tabla limpia)
  - Seguro de ejecutar múltiples veces
  - Los IDs se regeneran cada vez
"""

import sys
from pathlib import Path

# Agregar carpeta padre al path (para importar 'app')
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.database import SessionLocal, Base, engine
from app.models import Estudiante
from sqlalchemy.orm import Session


def limpiar_bd(db: Session):
    """
    🗑️ FUNCIÓN: limpiar_bd()

    **QUÉ**: Elimina todos los estudiantes existentes.

    **PARA QUÉ**: Garantizar que cada ejecución de seed comienza
      con tabla limpia (sin duplicados).

    **IMPACTO**: Tabla `estudiantes` completamente vacía.
    """
    print("\n🧹 Limpiando tabla estudiantes...")
    db.query(Estudiante).delete()
    db.commit()
    print("✓ Tabla limpia")


def crear_datos_prueba(db: Session):
    """
    🌱 FUNCIÓN: crear_datos_prueba()

    **QUÉ**: Inserta 8 estudiantes de ejemplo.

    **PARA QUÉ**: Tener datos realistas para probar CRUD operations.

    **IMPACTO**: BD poblada con datos variados.

    ESTUDIANTES:
      1. Juan Pérez García - 20 años
      2. María López López - 21 años
      3. Carlos Ramírez Martínez - 19 años
      4. Ana Martínez García - 22 años
      5. Diego Gonzales López - 20 años
      6. Sofia Rodríguez Torres - 21 años
      7. Pablo Hernández Silva - 23 años
      8. Laura García Fernández - 20 años
    """

    print("\n📝 Creando estudiantes de prueba...")

    estudiantes_data = [
        {
            "nombre": "Juan Pérez García",
            "email": "juan.perez@estudiantes.com",
            "edad": 20
        },
        {
            "nombre": "María López López",
            "email": "maria.lopez@estudiantes.com",
            "edad": 21
        },
        {
            "nombre": "Carlos Ramírez Martínez",
            "email": "carlos.ramirez@estudiantes.com",
            "edad": 19
        },
        {
            "nombre": "Ana Martínez García",
            "email": "ana.martinez@estudiantes.com",
            "edad": 22
        },
        {
            "nombre": "Diego Gonzales López",
            "email": "diego.gonzales@estudiantes.com",
            "edad": 20
        },
        {
            "nombre": "Sofia Rodríguez Torres",
            "email": "sofia.rodriguez@estudiantes.com",
            "edad": 21
        },
        {
            "nombre": "Pablo Hernández Silva",
            "email": "pablo.hernandez@estudiantes.com",
            "edad": 23
        },
        {
            "nombre": "Laura García Fernández",
            "email": "laura.garcia@estudiantes.com",
            "edad": 20
        }
    ]

    # Crear instancias
    for data in estudiantes_data:
        estudiante = Estudiante(
            nombre=data["nombre"],
            email=data["email"],
            edad=data["edad"]
        )
        db.add(estudiante)

    # Confirmar
    db.commit()

    # Contar
    total = db.query(Estudiante).count()
    print(f"✓ Creados {total} estudiantes")

    # Listar
    print("\n📊 Estudiantes cargados:")
    print("-" * 60)
    estudiantes = db.query(Estudiante).all()
    for est in estudiantes:
        edad_str = f", {est.edad} años" if est.edad else ""
        print(f"  {est.id}. {est.nombre}{edad_str}")
        print(f"     📧 {est.email}")
    print("-" * 60)


def seed():
    """
    🚀 FUNCIÓN: seed()

    **QUÉ**: Función principal que orquesta la carga de datos.

    **PROCESO**:
      1. Crear tablas (si no existen)
      2. Abrir sesión BD
      3. Limpiar datos existentes
      4. Cargar datos de prueba
      5. Mostrar resumen
    """

    print("\n" + "="*60)
    print("🌱 SEED: Cargando datos de prueba")
    print("="*60)

    try:
        # Crear tablas
        print("\n📦 Creando tablas...")
        Base.metadata.create_all(bind=engine)
        print("✓ Tablas listas")

        # Abrir sesión
        db = SessionLocal()

        # Limpiar y cargar
        limpiar_bd(db)
        crear_datos_prueba(db)

        db.close()

        # Resumen
        print("\n" + "="*60)
        print("✅ SEED COMPLETADO")
        print("="*60)
        print("\n📌 Próximos pasos:")
        print("  1. Ejecuta: uvicorn main:app --reload")
        print("  2. Abre: http://localhost:8000/docs")
        print("  3. Prueba: GET /estudiantes")
        print("\n")

    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    seed()
