"""
🗄️ MÓDULO: database.py

**QUÉ**: Configuración de la conexión a SQLite y motor de base de datos.

**PARA QUÉ**:
  - Centralizar la configuración de BD
  - Reutilizar la conexión en toda la aplicación
  - Facilitar cambios a otra BD en el futuro

**IMPACTO**: Si después necesitas cambiar de SQLite a PostgreSQL,
  solo cambias este archivo.

---
CONCEPTOS CLAVE:
  - SQLAlchemy: ORM (Object-Relational Mapping) que traduce Python ↔ SQL
  - Session: Sesión de conexión a la BD (como abrir una puerta)
  - SessionLocal: Factory para crear sesiones
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 🔌 Crear conexión a SQLite
# Qué: "sqlite:///./estudiantes.db" indica:
#   - sqlite:/// = usar SQLite
#   - ./ = en el directorio actual
#   - estudiantes.db = archivo de BD
# Para qué: Persistir datos en un archivo
# Impacto: Los datos sobreviven si reiniciamos la aplicación
DATABASE_URL = "sqlite:///./estudiantes.db"

# Crear motor (engine) de SQLAlchemy
# Qué: El motor es quien se comunica con la BD
# Para qué: Ejecutar comandos SQL a través de Python
# Impacto: No tenemos que escribir SQL directamente
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Necesario para SQLite
)

# 📋 SessionLocal: Factory para crear sesiones
# Qué: Factory es un patrón que crea objetos de forma controlada
# Para qué: Cada request HTTP crea su propia sesión (seguro y aislado)
# Impacto: Múltiples usuarios no interfieren entre sí
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 🏷️ Base: Clase base para todos los modelos
# Qué: Todos los modelos (Estudiante, Curso, etc) heredan de esta clase
# Para qué: SQLAlchemy sabe cómo convertir estos objetos a tablas SQL
# Impacto: Escribimos clases Python, SQLAlchemy crea las tablas automáticamente
Base = declarative_base()


def get_db():
    """
    FUNCIÓN: get_db()

    **QUÉ**: Genera sesiones de BD, una por request HTTP.

    **PARA QUÉ**: FastAPI inyecta esta sesión en cada endpoint.

    **IMPACTO**: Cada request HTTP tiene su propia conexión aislada.

    EJEMPLO DE USO (en routes.py):
        @app.get("/estudiantes")
        def obtener_estudiantes(db: Session = Depends(get_db)):
            # db es una sesión automática
            return db.query(Estudiante).all()
    """
    db = SessionLocal()
    try:
        yield db  # Proporciona la sesión al endpoint
    finally:
        db.close()  # Cierra la sesión cuando termina el request
