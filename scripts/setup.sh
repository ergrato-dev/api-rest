#!/bin/bash
# 📝 Script: Setup rápido con uv

# 🎯 OBJETIVO: Demostrar cómo iniciar proyecto con uv

echo "🚀 Setup del proyecto API REST Academia con uv"
echo ""

# 1️⃣ Instalar uv (si no lo tiene)
echo "1️⃣ Instalando uv (si es necesario)..."
if ! command -v uv &> /dev/null; then
    echo "   → uv no encontrado, instalando..."
    pip install uv
    echo "   ✓ uv instalado"
else
    echo "   ✓ uv ya está instalado: $(uv --version)"
fi

echo ""

# 2️⃣ Sincronizar (instalar dependencias)
echo "2️⃣ Sincronizando dependencias..."
uv sync
echo "   ✓ Dependencias instaladas"

echo ""

# 3️⃣ Verificar instalación
echo "3️⃣ Verificando entorno virtual..."
echo "   Ubicación: $(pwd)/.venv"
echo "   ✓ Python: $(.venv/bin/python --version)"

echo ""

# 4️⃣ Cargar datos de prueba
echo "4️⃣ Cargando datos de prueba..."
source .venv/bin/activate
python scripts/seed.py
deactivate

echo ""
echo "✅ Setup completado!"
echo ""
echo "📌 Próximos pasos:"
echo "   1. Activar: source .venv/bin/activate"
echo "   2. Ejecutar: uvicorn main:app --reload"
echo "   3. Probar: http://localhost:8000/docs"
echo ""
