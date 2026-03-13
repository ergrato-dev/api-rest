# 🧪 Scripts Auxiliares

Este directorio contiene scripts Python útiles para el proyecto.

## 📜 seed.py

**Carga datos de prueba en la BD**

### Uso

```bash
# Con venv activado
python scripts/seed.py
```

### Qué hace

1. ✅ Crea tablas (si no existen)
2. 🧹 Limpia tabla `estudiantes` (borra datos anteriores)
3. 📝 Inserta 8 estudiantes de ejemplo
4. ✓ Confirma cambios en BD

### Resultado

Después de ejecutar:

- BD tiene 8 estudiantes precargados
- GET /estudiantes retorna los 8 estudiantes
- Tabla lista para probar CRUD

### Ejemplo de uso completo

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Cargar datos de prueba
python scripts/seed.py

# 3. Ejecutar API
uvicorn main:app --reload

# 4. Probar (en Swagger UI)
# GET http://localhost:8000/students → ve 8 estudiantes
```

### Seguro de ejecutar varias veces

- Cada ejecución limpia tabla antes
- Sin problema ejecutar 2+ veces
- Útil para "resetear" datos

---

## 📋 Futuras adiciones

Este directorio puede contener:

- Scripts de migración (cuando Use Alembic)
- Tests de performance
- Scripts de limpieza de BD
- Herramientas de administración
- Etc

Mantener patrón educativo: documentación clara en cada script.
