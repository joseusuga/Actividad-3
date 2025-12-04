from typing import Optional
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Actividad 3: Rutas y Parámetros",
    description="API mínima que demuestra rutas básicas, parámetros de ruta y de consulta (queries) sin Pydantic.",
    version="1.0.0",
)

# CORS (opcional, útil si probarás desde un frontend en otro origen)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # En producción, reemplaza con los orígenes permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", summary="Inicio")
def home():
    """Ruta raíz."
    Devuelve el mensaje de bienvenida exactamente como lo requieren las pruebas.
    """
    return {"mensaje": "Bienvenido..."}

@app.get("/item/{item_id}", summary="Leer item con parámetros de consulta opcionales")
def leer_item(item_id: int, q: Optional[str] = None, activo: bool = True):
    """Demuestra combinación de parámetro de ruta + query params.

    - item_id: parámetro de ruta (int)
    - q: parámetro de consulta opcional (str | None)
    - activo: parámetro de consulta opcional (bool, por defecto True)
    """
    return {
        "item_id": item_id,
        "q": q,
        "activo": activo
    }

@app.get("/saludo/{nombre}", summary="Saludo personalizado con parámetro de ruta")
def saludo(nombre: str):
    """Devuelve un saludo para el nombre proporcionado (incluye soporte para espacios y acentos)."""
    return {"saludo": f"¡Hola, {nombre}!"}

@app.get("/config", summary="Configuración con valores por defecto y validación de tipos")
def configuracion(modo: str = "produccion", version: float = 1.0):
    """Demuestra parámetros de consulta con valores por defecto y validación automática de tipos.

    - modo: str con valor por defecto 'produccion'
    - version: float con valor por defecto 1.0
    """
    return {"modo": modo, "version": version}

if __name__ == "__main__":
    # Permite ejecutar con: python main.py
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)