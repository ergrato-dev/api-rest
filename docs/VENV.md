# 📋 Guía: Entorno Virtual (venv)

## ¿Qué es venv?

**venv** = **Virtual Environment** (Entorno Virtual en Python)

**QUÉ**: Carpeta aislada que contiene:

- Su propia versión de Python
- Sus propias librerías/dependencias
- Separado del Python del sistema

**PARA QUÉ**:

- Evitar conflictos de versiones entre proyectos
- Mantener proyecto limpio y reproducible
- Facilitar colaboración (todos igual)
- Aislar dependencias del sistema

**IMPACTO**: Mismo proyecto funciona en cualquier máquina con mismo venv.

---

## Cómo Usar venv en Este Proyecto

### 1️⃣ Crear venv (primera vez)

```bash
# Linux/Mac
python3 -m venv venv

# Windows
python -m venv venv
```

Se crea carpeta `venv/` (ignorada en .gitignore, no commitear).

### 2️⃣ Activar venv

```bash
# Linux/Mac
source venv/bin/activate

# Windows
venv\Scripts\activate
```

Indicador: verás `(venv)` en tu terminal.

### 3️⃣ Instalar dependencias

```bash
# Con venv activo
pip install -r requirements.txt
```

Las librerías se instalan **dentro de venv**, no en el sistema.

### 4️⃣ Desactivar venv (si necesitas)

```bash
deactivate
```

El `(venv)` desaparece de la terminal.

---

## Workflow Típico

```bash
# Abres terminal
$ pwd
/home/usuario/proyecto/api-rest

# Activar venv
$ source venv/bin/activate
(venv) $

# Ya está listo - puedes ejecutar:
(venv) $ uvicorn main:app --reload

# Cuando terminas:
(venv) $ deactivate
$
```

---

## Verificar venv

```bash
# Ver qué Python estás usando
which python       # Debería mostrar .../venv/bin/python

# Verificar librerías instaladas
pip list

# Verificar que venv está activo
echo $VIRTUAL_ENV   # Debería mostrar ruta a venv/
```

---

## ¿Qué NO Commitear?

El archivo `.gitignore` ya incluye:

```
venv/
env/
ENV/
.venv
```

**Esto es importante**: Cada desarrollador crea su propio venv.

---

## Colaboración

Cuando trabajas con otros:

### Tú creates código, el otro lo descarga

```bash
# Otro desarrollador descarga tu código
$ git clone https://...

# En su máquina crea su propio venv
$ python3 -m venv venv
$ source venv/bin/activate

# Instala mismo requirements.txt
$ pip install -r requirements.txt

# ¡Ambos tienen idéntico entorno!
```

---

## Diferencia: venv vs Python del Sistema

```
┌─────────────────────────────────────┐
│ PYTHON DEL SISTEMA                  │
│ /usr/bin/python3                    │
├─────────────────────────────────────┤
│ Librerías globales:                 │
│ - FastAPI                           │
│ - NumPy                             │
│ - Django                            │
│ - Otros proyectos                   │
│                                     │
│ ⚠️ Conflictos potenciales            │
│ ⚠️ Difícil reproducir                │
└─────────────────────────────────────┘

┌──────────────────────────────────────┐
│ VENV AISLADO                         │
│ proyecto/venv/bin/python             │
├──────────────────────────────────────┤
│ Librerías del proyecto:              │
│ - FastAPI==0.104.1                   │
│ - SQLAlchemy==2.0.23                 │
│                                      │
│ ✅ Sin conflictos                     │
│ ✅ Reproducible                       │
│ ✅ Seguro                            │
└──────────────────────────────────────┘
```

---

## Troubleshooting

### Problema: "command not found: python3"

**Solución**: Instala Python https://www.python.org

### Problema: venv no activa

**Solución**:

```bash
# Verifica que exista
ls -la venv/

# Intenta activar manualmente
bash venv/bin/activate

# O en fish shell
source venv/bin/activate.fish
```

### Problema: "ModuleNotFoundError: No module named 'fastapi'"

**Significa**: venv no está activado o debes instalar dependencias.

**Solución**:

```bash
# Verifica que esté activado (debería ver (venv))
which python

# Si no es de venv, activa
source venv/bin/activate

# Si no está instalado, instala
pip install -r requirements.txt
```

---

## Resumen

| Acción               | Comando                           |
| -------------------- | --------------------------------- |
| **Crear venv**       | `python3 -m venv venv`            |
| **Activar**          | `source venv/bin/activate`        |
| **Instalar deps**    | `pip install -r requirements.txt` |
| **Ver instaladas**   | `pip list`                        |
| **Agregar librería** | `pip install fastapi`             |
| **Desactivar**       | `deactivate`                      |

**Regla de oro**: Siempre activar venv antes de trabajar. 🐍
