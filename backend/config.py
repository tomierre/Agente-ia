"""Configuración del backend - Carga de variables de entorno y rutas."""
import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables de entorno desde .env (en la raíz del proyecto)
BASE_DIR = Path(__file__).parent.parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

# Validar que GEMINI_API_KEY existe
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY no encontrada en el archivo .env. "
        "Por favor, crea un archivo .env con GEMINI_API_KEY=tu_api_key"
    )

# Configuración de rutas (BASE_DIR ya está definido arriba)
KNOWLEDGE_DIR = BASE_DIR / "knowledge"
CHROMA_DB_DIR = BASE_DIR / "chroma_db"

# Crear directorios si no existen
KNOWLEDGE_DIR.mkdir(exist_ok=True)
CHROMA_DB_DIR.mkdir(exist_ok=True)
