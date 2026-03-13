"""
🧪 EJEMPLOS: Cómo usar la API

**NOTA**: Este archivo es un ejemplo de cómo hacer requests a la API.
Para ejecutar estos ejemplos, primero inicia la API:

    uvicorn main:app --reload

Luego ejecuta este archivo en otra terminal:

    python ejemplos/test_api.py

O usa las instrucciones de curl/Postman en los comentarios.
"""

import requests
import json
from typing import Optional

# ========================================
# 📍 URL BASE DE LA API
# ========================================

BASE_URL = "http://localhost:8000"
ENDPOINT_ESTUDIANTES = f"{BASE_URL}/estudiantes"


# ========================================
# ✨ FUNCIONES AUXILIARES
# ========================================

def imprimir_respuesta(metodo: str, endpoint: str, status: int, datos: dict):
    """
    Imprime la respuesta de forma legible.

    QUÉ: Función auxiliar para debugging
    PARA QUÉ: Ver respuestas de forma estructurada
    IMPACTO: Facilita entender qué está pasando
    """
    print(f"\n{'='*60}")
    print(f"📡 {metodo} {endpoint}")
    print(f"Status Code: {status}")
    print(f"Response:")
    print(json.dumps(datos, indent=2, ensure_ascii=False))
    print(f"{'='*60}\n")


def manejar_error(respuesta: requests.Response):
    """
    Si hay error, imprime detalles.
    """
    print(f"❌ ERROR {respuesta.status_code}")
    try:
        print(respuesta.json())
    except:
        print(respuesta.text)


# ========================================
# 1️⃣ CREATE: Crear nuevo estudiante
# ========================================

def crear_estudiante(nombre: str, email: str, edad: Optional[int] = None) -> Optional[dict]:
    """
    ➕ CREAR ESTUDIANTE

    QUÉ: Envía request POST para crear nuevo registro
    PARA QUÉ: Registrar estudiantes en la BD
    IMPACTO: Se crea nuevo registro con ID auto-generado

    PARÁMETROS:
      - nombre: Nombre del estudiante
      - email: Email válido
      - edad: Edad (opcional)

    RETORNA: Datos del estudiante creado o None si error
    """

    datos = {
        "nombre": nombre,
        "email": email,
    }

    if edad is not None:
        datos["edad"] = edad

    respuesta = requests.post(ENDPOINT_ESTUDIANTES, json=datos)

    if respuesta.status_code == 201:
        resultado = respuesta.json()
        imprimir_respuesta("POST", ENDPOINT_ESTUDIANTES, respuesta.status_code, resultado)
        return resultado
    else:
        manejar_error(respuesta)
        return None


def crear_estudiante_curl():
    """
    Equivalente en curl:

    curl -X POST "http://localhost:8000/estudiantes" \
      -H "Content-Type: application/json" \
      -d '{
        "nombre": "Juan Pérez",
        "email": "juan@ejemplo.com",
        "edad": 20
      }'
    """
    pass


# ========================================
# 2️⃣ READ: Obtener estudiantes
# ========================================

def obtener_todos_estudiantes(skip: int = 0, limit: int = 10) -> Optional[list]:
    """
    📚 OBTENER TODOS LOS ESTUDIANTES

    PARÁMETROS:
      - skip: Cuántos registros saltar (para paginación)
      - limit: Máximos registros a retornar

    EJEMPLO:
      # Primeros 10
      obtener_todos_estudiantes(skip=0, limit=10)

      # Página 2 (registros 10-20)
      obtener_todos_estudiantes(skip=10, limit=10)
    """

    params = {"skip": skip, "limit": limit}
    respuesta = requests.get(ENDPOINT_ESTUDIANTES, params=params)

    if respuesta.status_code == 200:
        resultado = respuesta.json()
        imprimir_respuesta("GET", f"{ENDPOINT_ESTUDIANTES}?skip={skip}&limit={limit}",
                          respuesta.status_code, resultado)
        return resultado
    else:
        manejar_error(respuesta)
        return None


def obtener_todos_estudiantes_curl():
    """
    curl -X GET "http://localhost:8000/estudiantes"

    Con paginación:
    curl -X GET "http://localhost:8000/estudiantes?skip=0&limit=5"
    """
    pass


def obtener_estudiante_por_id(estudiante_id: int) -> Optional[dict]:
    """
    🔍 OBTENER UN ESTUDIANTE POR ID

    PARÁMETRO:
      - estudiante_id: ID del estudiante

    RETORNA: Datos del estudiante o None
    """

    endpoint = f"{ENDPOINT_ESTUDIANTES}/{estudiante_id}"
    respuesta = requests.get(endpoint)

    if respuesta.status_code == 200:
        resultado = respuesta.json()
        imprimir_respuesta("GET", endpoint, respuesta.status_code, resultado)
        return resultado
    else:
        manejar_error(respuesta)
        return None


def obtener_estudiante_por_id_curl():
    """
    curl -X GET "http://localhost:8000/estudiantes/1"
    """
    pass


# ========================================
# 3️⃣ UPDATE: Actualizar estudiante
# ========================================

def actualizar_estudiante(estudiante_id: int, **kwargs) -> Optional[dict]:
    """
    ✏️ ACTUALIZAR ESTUDIANTE

    QUÉ: Envía request PUT para actualizar registro
    PARA QUÉ: Cambiar datos del estudiante
    IMPACTO: Solo se actualizan campos enviados

    PARÁMETROS (kwargs):
      - nombre: Nuevo nombre (opcional)
      - email: Nuevo email (opcional)
      - edad: Nueva edad (opcional)

    EJEMPLOS:
      # Actualizar solo edad
      actualizar_estudiante(1, edad=25)

      # Actualizar nombre y email
      actualizar_estudiante(1, nombre="Juan Nuevo", email="juan_nuevo@ejemplo.com")
    """

    endpoint = f"{ENDPOINT_ESTUDIANTES}/{estudiante_id}"
    respuesta = requests.put(endpoint, json=kwargs)

    if respuesta.status_code == 200:
        resultado = respuesta.json()
        imprimir_respuesta("PUT", endpoint, respuesta.status_code, resultado)
        return resultado
    else:
        manejar_error(respuesta)
        return None


def actualizar_estudiante_curl():
    """
    # Actualizar solo edad
    curl -X PUT "http://localhost:8000/estudiantes/1" \
      -H "Content-Type: application/json" \
      -d '{"edad": 25}'

    # Actualizar nombre y email
    curl -X PUT "http://localhost:8000/estudiantes/1" \
      -H "Content-Type: application/json" \
      -d '{
        "nombre": "Juan Carlos",
        "email": "juan_carlos@ejemplo.com"
      }'
    """
    pass


# ========================================
# 4️⃣ DELETE: Eliminar estudiante
# ========================================

def eliminar_estudiante(estudiante_id: int) -> Optional[dict]:
    """
    ❌ ELIMINAR ESTUDIANTE

    QUÉ: Envía request DELETE para eliminar registro
    PARA QUÉ: Remover estudiantes
    ⚠️ ADVERTENCIA: Esta operación NO se puede deshacer

    PARÁMETRO:
      - estudiante_id: ID del estudiante a eliminar

    RETORNA: Datos del estudiante eliminado (confirmación)
    """

    endpoint = f"{ENDPOINT_ESTUDIANTES}/{estudiante_id}"
    respuesta = requests.delete(endpoint)

    if respuesta.status_code == 200:
        resultado = respuesta.json()
        print(f"\n⚠️ ESTUDIANTE ELIMINADO:")
        imprimir_respuesta("DELETE", endpoint, respuesta.status_code, resultado)
        return resultado
    else:
        manejar_error(respuesta)
        return None


def eliminar_estudiante_curl():
    """
    curl -X DELETE "http://localhost:8000/estudiantes/1"
    """
    pass


# ========================================
# 🧪 EJECUTAR EJEMPLOS
# ========================================

def main():
    """
    Ejecuta todos los ejemplos en orden.
    """

    print("\n" + "="*60)
    print("🎓 EJEMPLOS DE USO: API REST con FastAPI")
    print("="*60)

    # ✨ 1. CREAR DOS ESTUDIANTES
    print("\n1️⃣ CREAR ESTUDIANTES")
    print("-" * 60)

    estudiante1 = crear_estudiante(
        nombre="Juan Pérez García",
        email="juan.perez@ejemplo.com",
        edad=20
    )

    if not estudiante1:
        print("❌ Error al crear primer estudiante. ¿Está la API corriendo?")
        print("Ejecuta: uvicorn main:app --reload")
        return

    estudiante1_id = estudiante1["id"]

    estudiante2 = crear_estudiante(
        nombre="María López López",
        email="maria.lopez@ejemplo.com",
        edad=21
    )

    estudiante2_id = estudiante2["id"]

    # 📚 2. LEER TODOS
    print("\n2️⃣ OBTENER TODOS LOS ESTUDIANTES")
    print("-" * 60)

    todos = obtener_todos_estudiantes(skip=0, limit=10)

    if todos:
        print(f"✓ Se encontraron {len(todos)} estudiante(s)")

    # 🔍 3. LEER UNO ESPECÍFICO
    print("\n3️⃣ OBTENER ESTUDIANTE ESPECÍFICO")
    print("-" * 60)

    estudiante = obtener_estudiante_por_id(estudiante1_id)

    # ✏️ 4. ACTUALIZAR
    print("\n4️⃣ ACTUALIZAR ESTUDIANTE")
    print("-" * 60)

    actualizado = actualizar_estudiante(
        estudiante1_id,
        edad=22,
        nombre="Juan Pérez García Actualizado"
    )

    # Verificar cambios
    print("\n   Verificando cambios...")
    v actualización = obtener_estudiante_por_id(estudiante1_id)

    # ❌ 5. ELIMINAR
    print("\n5️⃣ ELIMINAR ESTUDIANTE")
    print("-" * 60)

    eliminado = eliminar_estudiante(estudiante2_id)

    # Verificar eliminación
    print("\n   Verificando que fue eliminado...")
    resultado = obtener_estudiante_por_id(estudiante2_id)
    if resultado is None:
        print("✓ Confirmado: estudiante fue eliminado")

    # 📊 6. LISTAR FINALES
    print("\n6️⃣ ESTADO FINAL")
    print("-" * 60)

    finales = obtener_todos_estudiantes(skip=0, limit=10)
    if finales:
        print(f"✓ Estudiantes activos: {len(finales)}")

    print("\n" + "="*60)
    print("✅ EJEMPLOS COMPLETADOS")
    print("="*60)


# ========================================
# 🏃 EJECUTAR
# ========================================

if __name__ == "__main__":
    """
    RECUERDA:
    1. Instala dependencias: pip install -r requirements.txt
    2. Inicia API: uvicorn main:app --reload
    3. En otra terminal: python ejemplos/test_api.py
    """

    main()
