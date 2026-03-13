# API REST con FastAPI y SQLite - Proyecto Académico

⏱️ **¿Tienes 5 minutos?** → Lee [docs/INICIO-RAPIDO.md](docs/INICIO-RAPIDO.md) para empezar ahora mismo.

---

## 📚 Propósito Educativo

Este proyecto es una **introducción práctica** a los conceptos fundamentales de APIs REST usando **FastAPI** (framework moderno para Python) y **SQLite** (base de datos ligera).

### ¿Cuál es el contexto?

- **Público**: Estudiantes con bases en Python
- **Objetivo**: Entender cómo funcionan las APIs REST desde cero
- **Competencias**: CRUD, HTTP, validación de datos, base de datos

---

## 🎯 Operaciones Principales (CRUD)

| Operación      | Método HTTP | Endpoint            | Descripción                     |
| -------------- | ----------- | ------------------- | ------------------------------- |
| **CREATE**     | POST        | `/estudiantes`      | Crear un nuevo estudiante       |
| **READ**       | GET         | `/estudiantes`      | Obtener lista de estudiantes    |
| **READ (uno)** | GET         | `/estudiantes/{id}` | Obtener estudiante por ID       |
| **UPDATE**     | PUT         | `/estudiantes/{id}` | Actualizar datos del estudiante |
| **DELETE**     | DELETE      | `/estudiantes/{id}` | Eliminar un estudiante          |

---

## 🚀 Inicio Rápido

### Opción A: Con `uv` (Recomendado - Moderno y Rápido) ⚡

Si aún no tienes `uv`, instálalo:

```bash
# Linux/Mac
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# O via pip
pip install uv
```

Luego:

```bash
# 1. Crear entorno virtual automáticamente e instalar dependencias
uv sync

# 2. Activar entorno virtual
source .venv/bin/activate

# En Windows
.venv\Scripts\activate
```

**¿Qué hace `uv sync`?**

- Crea entorno virtual en `.venv/`
- Instala todas las dependencias de `pyproject.toml`
- Crea archivo `uv.lock` para reproducibilidad

---

### Opción B: Con `pip` (Tradicional) 📦

Si prefieres pip:

```bash
# 1. Crear entorno virtual (una sola vez)
python3 -m venv venv

# 2. Activar entorno virtual
source venv/bin/activate     # Linux/Mac
# o
venv\Scripts\activate        # Windows

# 3. Instalar dependencias
pip install -r requirements.txt
```

---

### 3. Cargar datos de prueba (ambas opciones)

```bash
python scripts/seed.py
```

Esto cargará **8 estudiantes de ejemplo** en la BD para probar la API sin crear datos manualmente.

### 4. Ejecutar la aplicación

```bash
uvicorn main:app --reload
```

El servidor estará disponible en: `http://localhost:8000`

### 5. Acceder a la documentación interactiva

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/

---

## 📁 Estructura del Proyecto

```
api-rest-academia/
├── main.py                 # Punto de entrada de la aplicación
├── pyproject.toml         # Configuración del proyecto (dependencias con uv)
├── requirements.txt       # Alternativa tradicional (pip)
├── uv.lock               # Lock file de uv (reproducibilidad)
├── copilot-instructions.md # Guía para Copilot
├── .gitignore            # Archivos a ignorar en Git
├── .python-version       # Versión recomendada
├── .env.example          # Variables de entorno (plantilla)
│
├── app/                  # Paquete principal
│   ├── __init__.py
│   ├── database.py       # Configuración de SQLite
│   ├── models.py         # Modelos SQLAlchemy (BD)
│   ├── schemas.py        # Esquemas Pydantic (validación)
│   ├── crud.py           # Lógica de CRUD
│   └── routes.py         # Endpoints (rutas)
│
├── scripts/              # Scripts auxiliares
│   ├── seed.py          # Carga datos de prueba en BD
│   └── README.md        # Documentación de scripts
│
├── docs/                 # Documentación educativa
│   ├── CONCEPTOS.md     # Conceptos REST y API
│   ├── ESTRUCTURA.md    # Explicación de la arquitectura
│   ├── VENV.md          # Guía de entorno virtual
│   └── UV.md            # Guía de uv (gestor de dependencias moderno)
│
├── ejemplos/            # Ejemplos de uso
│   └── test_api.py      # Script para probar endpoints
│
└── .venv/ (o venv/)    # Entorno virtual (⚠️ NO commitear)
    └── (se crea con: uv sync ó python3 -m venv venv)
```

---

## 🧠 Cómo aprender con este proyecto

### Paso 1: Entender los conceptos

- Lee [UV.md](docs/UV.md) para aprender sobre `uv` (recomendado vs pip) o [VENV.md](docs/VENV.md) para entender entornos virtuales
- Lee [CONCEPTOS.md](docs/CONCEPTOS.md) para entender qué es REST y una API

### Paso 2: Analizar la estructura

- Lee [ESTRUCTURA.md](docs/ESTRUCTURA.md) para ver cómo se organiza el código
- Revisa cada archivo en orden: `database.py` → `models.py` → `schemas.py` → `crud.py` → `routes.py`

### Paso 3: Ejecutar y experimentar

- Corre la aplicación y usa Swagger UI para probar endpoints
- Modifica los ejemplos en `ejemplos/test_api.py`
- Intenta añadir nuevos campos o operaciones

---

## 💡 Concepto Fundamental: Separación de Capas

```
REQUEST (Cliente)
    ↓
routes.py (¿Qué endpoint se llamó?)
    ↓
schemas.py (¿Los datos son válidos?)
    ↓
crud.py (¿Qué operación en BD?)
    ↓
models.py + database.py (Acceso a datos)
    ↓
RESPONSE (JSON)
```

Cada "capa" tiene una responsabilidad clara. **¡Esto es importante para código escalable!**

---

## 🔍 Recursos Complementarios

- [FastAPI Official Docs](https://fastapi.tiangolo.com/)
- [SQLAlchemy Tutorial](https://docs.sqlalchemy.org/)
- [HTTP Methods & Status Codes](https://httpwg.org/specs/rfc7231.html)

---

## 🆘 Solucionar Problemas Comunes

### ❌ "ModuleNotFoundError: No module named 'fastapi'"

**Causa**: venv no está activado o dependencias no instaladas.

**Solución**:

```bash
# 1. Verifica que venv esté activo (debería ver (venv))
which python

# 2. Si no, activa venv
source venv/bin/activate

# 3. Instala dependencias
pip install -r requirements.txt
```

### ❌ "command not found: uvicorn"

**Causa**: Mismo que arriba - venv no activo.

**Solución**: Activa venv primero (ver arriba).

### ❌ "Port 8000 already in use"

**Causa**: Otra instancia de FastAPI corriendo en puerto 8000.

**Solución**:

```bash
# Usa otro puerto
uvicorn main:app --reload --port 8001

# O mata el proceso
lsof -i :8000
kill -9 <PID>
```

### ❌ GET /estudiantes retorna tabla vacía

**Causa**: BD no tiene datos.

**Solución**: Carga datos de prueba.

```bash
# Con venv activo
python scripts/seed.py

# Luego GET /estudiantes mostrará 8 estudiantes
```

### ❌ "Permission denied: 'venv/bin/python'"

**Causa**: Permisos incorrectos.

**Solución**:

```bash
chmod +x venv/bin/python
# O recrea venv
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## 📝 Notas para Instructores

- **Tiempo estimado**: 4-6 horas de estudio activo
- **Dificultad**: Intermedia (requiere Python básico)
- **Requisitos previos**:
  - Python 3.10+ instalado
  - Conocimiento básico de terminal/cmd
  - (Opcional) `uv` instalado para mejor experiencia
- **Opciones de Setup**:

  **Opción A: Con `uv` (Recomendada - Moderno)** ⚡

  ```bash
  pip install uv          # Primera vez
  uv sync                 # Instala + crea venv automáticamente
  source .venv/bin/activate
  python scripts/seed.py
  uvicorn main:app --reload
  ```

  **Opción B: Con `pip` (Tradicional)** 📦

  ```bash
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt
  python scripts/seed.py
  uvicorn main:app --reload
  ```

- **Documentación complementaria para estudiantes**:
  - [UV.md](docs/UV.md) - Entender `uv` (moderno) vs `pip`
  - [UV-REFERENCIA.md](docs/UV-REFERENCIA.md) - Comandos rápidos de `uv`
  - [VENV.md](docs/VENV.md) - Entorno virtual

- **Extensiones sugeridas**:
  - Autenticación con JWT
  - Paginación avanzada
  - Validaciones complejas
  - Tests unitarios con pytest
  - Usar `uv add` para agregar dependencias
