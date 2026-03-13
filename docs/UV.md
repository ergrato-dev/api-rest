# 🚀 uv: Gestor de Dependencias Moderno

## ¿Qué es `uv`?

**uv** = **Unified Virtual environments and Packaging** (Gestor de paquetes y entornos unificado)

**QUÉ**: Herramienta moderna (escrita en Rust) para gestionar dependencias Python, creada por Astral (mismo equipo que Ruff).

**PARA QUÉ**: Reemplaza `pip`, `venv` y `requirements.txt` con una solución más rápida, segura y moderna.

**IMPACTO**: 10-100x más rápido que pip, mejor resolución de dependencias, reproducibilidad garantizada.

---

## Comparativa: pip vs uv

| Aspecto                 | pip                       | uv                   |
| ----------------------- | ------------------------- | -------------------- |
| **Velocidad**           | Lenta (~5-30s)            | Rápida (~0.5-5s)     |
| **Configuración**       | requirements.txt          | pyproject.toml       |
| **Reproducibilidad**    | requirements.txt limitado | uv.lock robusto      |
| **Lock file**           | pip-compile (adicional)   | Integrado            |
| **Instalación de venv** | `python -m venv`          | `uv sync` (incluido) |
| **Lenguaje**            | Python                    | Rust (rápido)        |
| **Estándar moderno**    | ❌ Antiguo                | ✅ PEP 517/518       |

---

## Instalación

### Linux/Mac

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

O via pip:

```bash
pip install uv
```

### Windows (PowerShell)

```powershell
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Verificar instalación

```bash
uv --version
# Debería mostrar: uv 0.x.x
```

---

## Archivos de Configuración

### `pyproject.toml` - Configuración del Proyecto

```toml
[project]
name = "api-rest-academia"
version = "1.0.0"
description = "Aprende API REST"
requires-python = ">=3.10"

dependencies = [
    "fastapi==0.104.1",
    "uvicorn[standard]==0.24.0",
    "sqlalchemy==2.0.23",
    "pydantic==2.5.0",
]

[project.optional-dependencies]
dev = [
    "pytest==7.4.3",
    "pytest-asyncio==0.21.1",
]
```

**QUÉ**: Archivo estándar moderno de Python (PEP 517/518).

**PARA QUÉ**: Define proyecto, versión, dependencias y metadatos en un solo lugar.

**IMPACTO**: Más claro, más estándar, mejor para reproducibilidad.

### `uv.lock` - Archivo de Lock

```
#⚙️ AUTO-GENERADO POR UV
# Contiene EXACT versions de todas las dependencias
fastapi==0.104.1
uvicorn==0.24.0
...
```

**QUÉ**: Archivo que registra versiones exactas instaladas.

**PARA QUÉ**: Garantizar que Everyone instale exactamente las mismas versiones.

**IMPACTO**: Si tu código funciona hoy, funciona igual en 1 año o en otra máquina.

---

## Flujo de Trabajo con uv

### 1️⃣ Sincronizar (Instalar Dependencias)

```bash
# Primera vez
uv sync

# Qué hace:
# 1. Crea entorno virtual en .venv/
# 2. Instala todas las dependencias de pyproject.toml
# 3. Genera/actualiza uv.lock
# 4. Listo para usar
```

### 2️⃣ Activar Entorno Virtual

```bash
# Linux/Mac
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### 3️⃣ Instalar Nueva Dependencia

```bash
# Sin uv (antiguo)
pip install requests
pip freeze > requirements.txt

# Con uv (moderno)
uv add requests

# Qué hace:
# 1. Instala requests
# 2. Actualiza pyproject.toml automáticamente
# 3. Actualiza uv.lock automáticamente
# ¡Todo automático!
```

### 4️⃣ Actualizar Todo

```bash
# Actualizar a versiones más nuevas (dentro de constraints)
uv sync --upgrade
```

### 5️⃣ Instalar Dependencias de Desarrollo

```bash
# Instalar pytest y tools de dev
uv sync --group dev

# O agregar:
uv add --group dev pytest
```

---

## Ventajas Educativas

### ✅ 1. Estándar Moderno

- `pyproject.toml` es estándar de la industria
- Los estudiantes aprenden lo que usan profesionales
- No requieren `requirements.txt` (puede generarse si necesita)

### ✅ 2. Reproducibilidad

- `uv.lock` garantiza exactitud
- Mismo proyecto = mismo resultado en cualquier máquina
- "Funciona en mi máquina" se elimina

### ✅ 3. Velocidad

- Instalación de dependencias es instant (~1s)
- Mejor experiencia de aprendizaje

### ✅ 4. Mejor Resolución

- Detecta conflictos de dependencias automáticamente
- Evita problemas complejos de pip

### ✅ 5. Menos Comandos

- `uv sync` hace todo (crear venv + instalar)
- `uv add` = instalar + actualizar archivos

---

## Ejemplo Práctico

### Antes (con pip)

```bash
# 1. Crear venv
python3 -m venv venv

# 2. Activar
source venv/bin/activate

# 3. Instalar
pip install -r requirements.txt

# 4. Agregar paquete
pip install requests
pip freeze > requirements.txt

# 5. Actualizar (buscar versiones, etc)
pip install --upgrade-all
# Riesgo: rompe compatibilidad
```

### Ahora (con uv)

```bash
# 1. Sincronizar (crea venv + instala)
uv sync

# 2. Activar
source .venv/bin/activate

# 3. Agregar paquete
uv add requests
# ¡Automático! No necesitas manualmente actualizar archivos

# 4. Actualizar (seguro)
uv sync --upgrade
# Respeta constraints en pyproject.toml
```

**Diferencia**: Menos pasos, menos errores, más seguro.

---

## Migración desde requirements.txt

Si tienes `requirements.txt`:

```bash
# 1. Crear pyproject.toml (lo provee el proyecto)
# O generar desde requirements.txt:
uv pip compile --all-extras -o requirements.txt pyproject.toml

# 2. Sincronizar
uv sync

# 3. Done - ahora usa pyproject.toml + uv.lock
```

---

## Gestión de Versiones

### En pyproject.toml

```toml
dependencies = [
    "fastapi==0.104.1",           # Versión exacta
    "uvicorn>=0.24.0",             # Mayor o igual
    "sqlalchemy>=2.0,<3.0",        # Rango
    "pydantic~=2.5",               # Compatible release
]
```

| Operator | Significado   | Ejemplo                      |
| -------- | ------------- | ---------------------------- |
| `==`     | Exacto        | `2.5.0` (solo esa)           |
| `>=`     | Mayor o igual | `>=2.5.0`                    |
| `~=`     | Compatible    | `~=2.5` (2.5.x okay, 3.0 no) |
| `<`      | Menor         | `<3.0`                       |
| `>`      | Mayor         | `>2.0`                       |

---

## Comandos Útiles

```bash
# Ver versión
uv --version

# Sincronizar (instalar dependencias)
uv sync

# Agregar paquete
uv add fastapi

# Agregar como dev dependency
uv add --group dev pytest

# Actualizar todo
uv sync --upgrade

# Ver que está instalado
uv pip list

# Desinstalar
uv remove package_name

# Ejecutar comando en venv sin activar
uv run python script.py

# Ejecutar uvicorn sin activar venv
uv run uvicorn main:app --reload
```

---

## Ejemplo: Usar sin Activar venv

Una ventaja de `uv`: puedes ejecutar comandos sin activar venv explícitamente.

```bash
# Método 1: Activar normalmente
source .venv/bin/activate
uvicorn main:app --reload

# Método 2: Con uv run (sin activar)
uv run uvicorn main:app --reload

# ¡Ambos funcionan! Elige tu preferencia.
```

---

## ¿Por Qué uv para Este Proyecto?

1. **Educativamente**: Enseña estándares modernos (no `pip` antiguo)
2. **Rápido**: Mejor UX para estudiantes (menos espera)
3. **Robusto**: `uv.lock` previene problemas de reproducibilidad
4. **Futuro**: La industria se mueve a pyproject.toml + herramientas modernas
5. **Opcional**: Mantiene `requirements.txt` para quién prefiera pip

---

## Si Prefieres pip

Sin problema. `pyproject.toml` está diseñado para ser compatible:

```bash
# Generar requirements.txt desde pyproject.toml
uv pip compile pyproject.toml -o requirements.txt

# O simplemente usa pip:
pip install -r requirements.txt
```

Ambos funcionan. Pero **uv es recomendado** para este proyecto.

---

## Resumen

| Concepto           | Explicación                                   |
| ------------------ | --------------------------------------------- |
| **uv**             | Gestor moderno, rápido, basado en Rust        |
| **pyproject.toml** | Configuración del proyecto (estándar moderno) |
| **uv.lock**        | Versiones exactas (reproducibilidad)          |
| **uv sync**        | Instala dependencias + crea venv              |
| **uv add**         | Agrega dependencia + actualiza files          |
| **.venv/**         | Entorno virtual en .venv (por defecto)        |

**Ventaja clave**: `uv` automatiza tareas repetitivas (actualizar archivos, resolver conflictos).

---

## Recursos

- [Sitio oficial de uv](https://astral.sh/uv)
- [Documentación completa](https://docs.astral.sh/uv)
- [Comparativa pip vs uv](https://astral.sh/blog/uv)
- [PEP 517 (build system)](https://www.python.org/dev/peps/pep-0517/)
- [PEP 518 (pyproject.toml)](https://www.python.org/dev/peps/pep-0518/)

¡`uv` es el presente y futuro de Python! 🚀
