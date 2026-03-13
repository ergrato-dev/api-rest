"""
🚀 APLICACIÓN PRINCIPAL: main.py

**QUÉ**: Punto de entrada de la aplicación FastAPI.

**PARA QUÉ**:
  - Crear instancia de FastAPI
  - Crear tablas en BD
  - Registrar rutas
  - Inicializar la aplicación

**IMPACTO**: Cuando ejecutas `uvicorn main:app`, este archivo se ejecuta.

---
FLUJO DE INICIO:
  1. Se importan módulos
  2. Se crea instancia FastAPI
  3. Se crean tablas en BD (si no existen)
  4. Se registran rutas
  5. Servidor inicia en puerto 8000
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.models import Estudiante
from app.routes import router


# 🎨 CREAR APLICACIÓN FASTAPI

app = FastAPI(
    title="API REST Academia - FastAPI",
    description="Proyecto educativo para aprender API REST con FastAPI y SQLite",
    version="1.0.0",
    docs_url="/docs",  # Swagger UI en /docs
    redoc_url="/redoc"  # ReDoc en /redoc
)
# PARA QUÉ: Estos parámetros se usan en documentación automática


# 🔧 CONFIGURAR CORS (Cross-Origin Resource Sharing)

# QUÉ: CORS permite que aplicaciones web (ej: frontend) accedan a esta API
# PARA QUÉ: Si tienes un frontend en otro dominio, necesitas habilitar CORS
# IMPACTO: Sin CORS, navegadores rechazarán requests desde otros dominios

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permitir todas las fuentes (en producción, especificar)
    allow_credentials=True,
    allow_methods=["*"],  # GET, POST, PUT, DELETE, etc.
    allow_headers=["*"],  # Todos los headers
)
# NOTA: En producción, reemplaza ["*"] por dominios específicos:
#   allow_origins=["http://localhost:3000", "https://midominio.com"]


# 📊 CREAR TABLAS EN BASE DE DATOS

# QUÉ: Base.metadata.create_all() crea tablas basadas en modelos
# PARA QUÉ: Garantizar que las tablas existan antes de usar la BD
# IMPACTO: Primera ejecución crea estudiantes.db y tabla "estudiantes"

Base.metadata.create_all(bind=engine)
# NOTA: Solo crea tablas que no existen (es seguro ejecutar siempre)


# 📦 REGISTRAR RUTAS

app.include_router(router)
# PARA QUÉ: Incluir todas los endpoints definidos en routes.py
# IMPACTO: Endpoints como POST /estudiantes ahora están disponibles


# 🏠 ENDPOINT RAÍZ (Health Check)

@app.get(
    "/",
    summary="Health Check",
    description="Verifica que la API está funcionando."
)
def raiz():
    """
    🔍 ENDPOINT: GET /

    **QUÉ**: Endpoint raíz (punto de entrada).

    **PARA QUÉ**:
      - Verificar que la API funciona
      - Health check para monitoreo

    **RESPUESTA**:
    {
        "mensaje": "API REST Academia con FastAPI",
        "version": "1.0.0",
        "documentacion": "http://localhost:8000/docs"
    }
    """

    return {
        "mensaje": "🚀 API REST Academia con FastAPI",
        "version": "1.0.0",
        "estudiantes_endpoint": "/estudiantes",
        "documentacion": "/docs"
    }


# 📚 GENERAR DOCUMENTACIÓN AUTOMÁTICA

# FastAPI genera automáticamente:
#   - Swagger UI en /docs (interfaz interactiva)
#   - ReDoc en /redoc (documentación HTML)
#   - OpenAPI schema en /openapi.json (especificación)
#
# Todo esto basado en:
#   - Docstrings de funciones
#   - Esquemas Pydantic
#   - Type hints de Python
#
# ¡Sin escribir un solo documento extra!


# 🎯 EJECUTAR APLICACIÓN

if __name__ == "__main__":
    import uvicorn

    # NOTA: En desarrollo, ejecuta en terminal:
    #   uvicorn main:app --reload
    #
    # En producción, usa Gunicorn:
    #   gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app

    uvicorn.run(
        "main:app",
        host="0.0.0.0",  # Escuchar en todas las interfaces
        port=8000,       # Puerto
        reload=True      # Recargar al modificar archivos (desarrollo)
    )
