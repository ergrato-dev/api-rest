# 🚀 Primeros Pasos: Inicio Rápido

## En 5 Minutos - Proyecto Funcionando

### Opción A: Con `uv` (⚡ Recomendado - Moderno)

```bash
# 1. Instalar uv (primera vez)
pip install uv

# 2. Sincronizar (crea .venv + instala todo)
uv sync

# 3. Activar entorno virtual
source .venv/bin/activate    # Linux/Mac
.venv\Scripts\activate       # Windows

# 4. Cargar datos de prueba
python scripts/seed.py

# 5. Ejecutar aplicación
uvicorn main:app --reload

# 6. Probar (abre en navegador)
# http://localhost:8000/docs
```

**Listo!** La API está funcionando con domatos de prueba.

### Opción B: Con `pip` (Tradicional)

```bash
# 1. Crear entorno virtual
python3 -m venv venv

# 2. Activar
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4-6. Same as Option A
python scripts/seed.py
uvicorn main:app --reload
# http://localhost:8000/docs
```

---

## ¿Cuál Elegir?

| Aspecto     | `uv`            | `pip`       |
| ----------- | --------------- | ----------- |
| Velocidad   | ⚡ Rápido       | Lento       |
| Moderno     | ✅ Sí           | ❌ No       |
| Fácil       | ✅ Fácil        | ✅ Fácil    |
| Recomendado | **RECOMENDADO** | Alternativa |

**Nuestra recomendación**: Usa `uv` para aprender los estándares modernos de Python.

---

## Después del Setup

### Ver Endpoints

```bash
# Swagger UI (interfaz gráfica interactive)
http://localhost:8000/docs

# Alternativa ReDoc
http://localhost:8000/redoc
```

### Cargar Más Datos

```bash
# Ejecutar seed para recargar 8 estudiantes
python scripts/seed.py
# Limpia la tabla y carga 8 estudiantes nuevos
```

### Detener Servidor

```bash
# En la terminal donde runs uvicorn
Ctrl+C
```

### Desactivar Entorno Virtual

```bash
deactivate
```

---

## Next Steps: Qué Aprender

1. **Lee README.md** - Entender proyecto
2. **Lee docs/CONCEPTOS.md** - Aprender REST/API
3. **Lee docs/UV.md** - Entender `uv` (si escoliste esa opción)
4. **Lee docs/ESTRUCTURA.md** - Cómo está organizado código
5. **Prueba en Swagger** - GET, POST, PUT, DELETE
6. **Lee código** database.py → models.py → schemas.py → crud.py → routes.py
7. **Experimenta** - Modifica, agrega campos, crea novo recurso
8. **Extiende** - Agrega autenticación, validaciones, etc

---

## Troubleshooting

### ❌ "uv: command not found"

```bash
pip install uv
```

### ❌ "ModuleNotFoundError: fastapi"

```bash
# Verifica que (.venv) esté activado
# Si no:
uv sync  # (con uv)
# o
pip install -r requirements.txt  # (con pip)
```

### ❌ "Port 8000 in use"

```bash
# Usa otro puerto
uvicorn main:app --reload --port 8001
```

### ❌ Tabla vacía en GET /estudiantes

```bash
python scripts/seed.py
```

---

## Comandos Útiles

```bash
# Ver que python estás usando
which python

# Ver librerías instaladas
pip list  (o: uv pip list)

# Agregar nueva dependencia
uv add nombre_paquete  (o: pip install nombre_paquete)

# Ver versión de uv
uv --version

# Actualizar dependencias
uv sync --upgrade
```

---

## Estructura de Carpetas

```
.
├── main.py              ← Punto de entrada
├── pyproject.toml       ← Configuración (uv)
├── requirements.txt     ← Alternativa (pip)
├── app/                 ← Código principal
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── routes.py
├── scripts/
│   └── seed.py         ← Cargar datos de prueba
├── docs/               ← Documentación
│   ├── CONCEPTOS.md    ← Teoría REST
│   ├── ESTRUCTURA.md   ← Cómo funciona
│   ├── UV.md           ← Guía de uv
│   └── VENV.md         ← Guía de venv
└── .venv/ (o venv/)    ← Entorno virtual (⚠️ NO commitear)
```

---

## ¿Preguntas?

1. **¿Qué es `uv`?** → Lee [docs/UV.md](docs/UV.md)
2. **¿Cómo funciona venv?** → Lee [docs/VENV.md](docs/VENV.md)
3. **¿Qué es REST?** → Lee [docs/CONCEPTOS.md](docs/CONCEPTOS.md)
4. **¿Cómo está organizado el código?** → Lee [docs/ESTRUCTURA.md](docs/ESTRUCTURA.md)
5. **Comandos rápidos de `uv`?** → Lee [docs/UV-REFERENCIA.md](docs/UV-REFERENCIA.md)

---

¡Ya tienes todo para empezar! 🎓

Abre http://localhost:8000/docs y ¡empieza a explorar! 🚀
