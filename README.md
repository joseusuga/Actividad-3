# Actividad 3 — Rutas, Parámetros de Ruta y Consulta (FastAPI)

API mínima construida con **FastAPI** que demuestra:
- Rutas básicas (`GET /`)
- Parámetros de ruta (`/saludo/{nombre}`, `/item/{item_id}`)
- Parámetros de consulta (queries) con tipos y valores por defecto (`/item`, `/config`)
- Documentación automática (`/docs` y `/redoc`)
- (Opcional) CORS habilitado para pruebas desde un frontend externo

---

## 📁 Estructura del proyecto

```
actividad3_fastapi_rutas_queries/
├─ main.py
├─ requirements.txt
├─ run.ps1
├─ run.sh
└─ README.md
```

---

## ✅ Requisitos previos

- Python 3.8+ (funciona bien también con 3.11/3.12/3.13)
- Pip actualizado

> **Instalación de dependencias** (no se usan librerías con compilación nativa):
> - `fastapi`
> - `uvicorn` (servidor ASGI)

---

## ⚙️ Instalación y ejecución

### 1) Clonar/extraer la carpeta
Descomprime la carpeta `actividad3_fastapi_rutas_queries` donde prefieras.

### 2) Crear y activar entorno virtual

**Windows (PowerShell):**
```powershell
cd actividad3_fastapi_rutas_queries
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

**Linux / macOS (bash/zsh):**
```bash
cd actividad3_fastapi_rutas_queries
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

### 3) Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4) Ejecutar el servidor
Dos opciones equivalentes:

- **Con Uvicorn directamente:**
```bash
uvicorn main:app --reload
```

- **Con Python (usa el bloque `if __name__ == "__main__"`):**
```bash
python main.py
```

El servidor queda en: <http://localhost:8000>

Documentación interactiva (Swagger UI): <http://localhost:8000/docs>  
ReDoc: <http://localhost:8000/redoc>

---

## 🧪 Pruebas esperadas

Asegúrate de que tu API responde exactamente como se describe:

| URL | Resultado esperado |
|-----|---------------------|
| `GET /` | `{"mensaje": "Bienvenido..."}` |
| `GET /item/42` | `{"item_id": 42, "q": null, "activo": true}` |
| `GET /item/10?q=busqueda&activo=false` | `{"item_id": 10, "q": "busqueda", "activo": false}` |
| `GET /saludo/María` | `{"saludo": "¡Hola, María!"}` |
| `GET /config?modo=dev&version=2.5` | `{"modo": "dev", "version": 2.5}` |
| `GET /item/0?q=&activo=true` | `{"item_id": 0, "q": "", "activo": true}` |
| `GET /saludo/José%20Luis` | `{"saludo": "¡Hola, José Luis!"}` |
| `GET /config` | `{"modo": "produccion", "version": 1.0}` |
| `GET /item/-7` | `{"item_id": -7, "q": null, "activo": true}` |
| `GET /config?modo=test&version=abc` | **422 Unprocessable Entity** (error de tipo en `version`) |

> **Notas**
> - Los booleanos del query param `activo` aceptan `true/false` (en minúsculas) y se convierten automáticamente a `True/False`.
> - Si envías `q=` vacío, su valor se interpreta como `""` (cadena vacía).
> - Si omites `q`, su valor será `null` (es decir, `None` en Python).
> - Si `version` no es convertible a `float` (`abc`), FastAPI responde `422`.

---

## 🌐 Probando rápidamente con el navegador

- <http://localhost:8000/>
- <http://localhost:8000/item/42>
- <http://localhost:8000/item/10?q=busqueda&activo=false>
- <http://localhost:8000/saludo/María>
- <http://localhost:8000/config?modo=dev&version=2.5>
- <http://localhost:8000/item/0?q=&activo=true>
- <http://localhost:8000/saludo/José%20Luis>
- <http://localhost:8000/config>
- <http://localhost:8000/item/-7>
- <http://localhost:8000/config?modo=test&version=abc>

---

## 💻 Probando con `curl`

> En Windows, usa `curl.exe` para evitar el alias de PowerShell.

```bash
# 1) Inicio
curl.exe http://localhost:8000/

# 2) Item simple
curl.exe http://localhost:8000/item/42

# 3) Item con queries
curl.exe "http://localhost:8000/item/10?q=busqueda&activo=false"

# 4) Saludo con acentos
curl.exe http://localhost:8000/saludo/Mar%C3%ADa

# 5) Config con tipos
curl.exe "http://localhost:8000/config?modo=dev&version=2.5"
```

---

## 🧠 ¿Qué se implementó?

- `app = FastAPI(...)`: instancia principal de la aplicación.
- **Rutas** definidas con decoradores `@app.get(...)`.
- **Parámetros de ruta** tipados (`item_id: int`, `nombre: str`).
- **Parámetros de consulta** con valores por defecto y tipos (`q: Optional[str] = None`, `activo: bool = True`, `version: float = 1.0`).
- **Validación automática**: si un query param no coincide con su tipo (ej. `version=abc`), responde `422`.
- **CORS**: habilitado con `CORSMiddleware` para facilitar pruebas desde frontends externos.
- **Auto-docs**: FastAPI expone `/docs` y `/redoc` sin configuración adicional.

---

## 🆘 Problemas comunes

- **El puerto 8000 ya está en uso** → prueba con `--port 8001` o cierra el proceso que usa el puerto.
- **PowerShell bloquea el script de activación** → abre PowerShell como admin y ejecuta:
  ```powershell
  Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
  ```
- **Caracteres con acentos/espacios** → la URL debe ir codificada (ej. `José Luis` → `Jos%C3%A9%20Luis`). El navegador suele hacerlo automáticamente.

---

¡Listo! Con esto cumples la **Actividad 3** exactamente como se especifica.