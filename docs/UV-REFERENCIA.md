# ⚡ Referencia Rápida: Comandos `uv`

## Setup Inicial

```bash
# 1. Instalar uv
pip install uv

# 2. Sincronizar (crear .venv + instalar dependencias)
uv sync

# 3. Activar entorno virtual
source .venv/bin/activate    # Linux/Mac
.venv\Scripts\activate       # Windows

# 4. Listo!
```

---

## Comandos Principales

### 🔄 Sincronizar (Instalar/Actualizar)

```bash
# Instalar dependencias del pyproject.toml en .venv
uv sync

# Actualizar a versiones más nuevas
uv sync --upgrade

# Instalar solo dependencias base (sin dev)
uv sync --only-dev

# Instalar solo dependencias de desarrollo
uv sync --group dev
```

### ➕ Agregar Dependencia

```bash
# Agregar librería normal
uv add fastapi

# Agregar versión específica
uv add "fastapi==0.104.1"

# Agregar con rango
uv add "sqlalchemy>=2.0,<3.0"

# Agregar como dev dependency (testing, etc)
uv add --group dev pytest

# Automatically updates pyproject.toml + uv.lock ✅
```

### ➖ Remover Dependencias

```bash
# Eliminar librería
uv remove fastapi

# Updates files automáticamente
```

### 📋 Ver Instaladas

```bash
# Listar todos los paquetes
uv pip list

# O desde uv
uv tree
```

### 🏃 Ejecutar Comandos

```bash
# Ejecutar sin activar .venv
uv run python script.py

# Ejecutar uvicorn sin activar
uv run uvicorn main:app --reload

# Muy útil para CI/CD
```

### 🔒 Lock File

```bash
# Actualizar uv.lock sin cambiar .venv
uv lock

# Regenerar desde cero
uv lock --refresh
```

### 🧹 Limpiar

```bash
# Eliminar .venv (si algo falla)
rm -rf .venv

# Recrear
uv sync
```

---

## Comparativa con pip

| Tarea                   | pip                   | uv               |
| ----------------------- | --------------------- | ---------------- |
| Instalar                | `pip install package` | `uv add package` |
| Actualizar requirements | Manual `pip freeze>`  | Automático       |
| Reproducibilidad        | Débil                 | Fuerte (uv.lock) |
| Velocidad               | Lenta                 | ⚡ Rápida        |
| Configuración           | requirements.txt      | pyproject.toml   |

---

## Flujo Típico

```bash
# Día 1: Setup inicial
pip install uv
uv sync
source .venv/bin/activate

# Para probar el proyecto
python scripts/seed.py
uvicorn main:app --reload

# Día 2+: Reactivar solamente
source .venv/bin/activate

# Si agregaste dependencias:
uv add nueva_libreria
uv sync

# Sin venv activado (útil):
uv run uvicorn main:app --reload
```

---

## Archivos Importantes

```
pyproject.toml    ← Define dependencias y proyecto
uv.lock          ← Versiones exactas (COMMITEAR en Git)
.venv/           ← Entorno virtual (NO commitear)
requirements.txt ← Backup si alguien usa pip
```

---

## Recursos

- [Sitio oficial uv](https://astral.sh/uv)
- [Documentación](https://docs.astral.sh/uv)
- [Leer docs/UV.md](../docs/UV.md) para entender conceptos

---

## ✅ Checklist Después del Setup

- [ ] `uv --version` funciona
- [ ] `uv sync` completó sin errores
- [ ] `.venv/` existe
- [ ] `source .venv/bin/activate` funciona
- [ ] `python scripts/seed.py` corre OK
- [ ] `uvicorn main:app --reload` inicia servidor

¡Listo! 🚀
