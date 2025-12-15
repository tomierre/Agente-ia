# Backend - FastAPI

## Estructura del Backend

```
backend/
├── __init__.py          # Paquete Python
├── main.py              # Aplicación FastAPI principal
├── rag_pipeline.py      # Pipeline RAG completo
├── config.py            # Configuración y variables de entorno
└── requirements.txt     # Dependencias Python
```

## Componentes Principales

### 1. main.py - Aplicación FastAPI

**Responsabilidades**:
- Definición de la aplicación FastAPI
- Configuración de CORS
- Endpoints de API
- Manejo de errores
- Inicialización del pipeline RAG

#### Endpoints

##### `GET /`

Endpoint de salud/raíz.

**Response**:
```json
{
  "message": "TechCorp RAG API está funcionando"
}
```

##### `POST /api/chat`

Endpoint principal para procesar mensajes del chat.

**Request Body**:
```json
{
  "message": "¿Cuáles son las políticas de vacaciones?",
  "conversation_history": [
    {
      "role": "user",
      "content": "Pregunta anterior"
    },
    {
      "role": "assistant",
      "content": "Respuesta anterior"
    }
  ]
}
```

**Response**:
```json
{
  "response": "Según las políticas de TechCorp...",
  "suggestions": [
    "¿Cómo se solicitan las vacaciones?",
    "¿Cuántos días de vacaciones tengo?"
  ]
}
```

**Código de Estado**:
- `200`: Éxito
- `400`: Mensaje vacío
- `500`: Error en procesamiento

#### Modelos Pydantic

**ChatRequest**:
```python
class ChatRequest(BaseModel):
    message: str
    conversation_history: list = []
```

**ChatResponse**:
```python
class ChatResponse(BaseModel):
    response: str
    suggestions: list = []
```

#### Event Handlers

**startup_event()**:
- Se ejecuta al iniciar el servidor
- Llama a `initialize_rag_pipeline()`
- Maneja errores de inicialización

### 2. config.py - Configuración

**Responsabilidades**:
- Carga de variables de entorno desde `.env`
- Validación de `GEMINI_API_KEY`
- Definición de rutas de directorios
- Creación automática de directorios necesarios

**Variables Configuradas**:
- `GEMINI_API_KEY`: API key de Google Gemini (requerida)
- `KNOWLEDGE_DIR`: Ruta al directorio de documentos (`/knowledge`)
- `CHROMA_DB_DIR`: Ruta al directorio de ChromaDB (`/chroma_db`)

**Validaciones**:
- Verifica que `GEMINI_API_KEY` existe
- Crea directorios si no existen
- Maneja errores de carga de `.env`

### 3. rag_pipeline.py - Pipeline RAG

Ver documentación detallada en [Pipeline RAG](rag-pipeline.md).

**Funciones principales**:
- `initialize_rag_pipeline()`: Inicialización del sistema RAG
- `query_rag()`: Procesamiento de consultas
- `generate_contextual_suggestions()`: Generación de sugerencias
- `extract_keywords()`: Extracción de palabras clave

## Flujo de Procesamiento

### 1. Inicialización (Startup)

```python
@app.on_event("startup")
async def startup_event():
    initialize_rag_pipeline()
```

**Proceso**:
1. Carga documentos desde `/knowledge`
2. Fragmenta documentos con `RecursiveCharacterTextSplitter`
3. Genera embeddings con GoogleGenerativeAIEmbeddings
4. Crea vector store en ChromaDB
5. Configura retriever con MMR
6. Crea chain de QA con RetrievalQA

### 2. Procesamiento de Consulta

```python
@app.post("/api/chat")
async def chat(request: ChatRequest):
    response = query_rag(request.message, request.conversation_history)
    suggestions = generate_contextual_suggestions(response, request.message)
    return ChatResponse(response=response, suggestions=suggestions)
```

**Proceso**:
1. Valida que el mensaje no esté vacío
2. Prepara historial de conversación
3. Llama a `query_rag()` con la pregunta e historial
4. Genera sugerencias contextuales
5. Retorna respuesta y sugerencias

## Configuración CORS

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Configuración**:
- Permite peticiones desde múltiples puertos de desarrollo
- Habilita credenciales (cookies, headers de autenticación)
- Permite todos los métodos HTTP
- Permite todos los headers

## Manejo de Errores

### Errores de Validación

```python
if not request.message or not request.message.strip():
    raise HTTPException(status_code=400, detail="El mensaje no puede estar vacío")
```

### Errores de Procesamiento

```python
except Exception as e:
    print(f"Error procesando mensaje: {e}")
    raise HTTPException(
        status_code=500,
        detail=f"Error al procesar el mensaje: {str(e)}"
    )
```

### Errores de Inicialización

```python
except Exception as e:
    print(f"Error al inicializar pipeline RAG: {e}")
    raise
```

## Logging y Debug

El backend utiliza `print()` para logging básico. Información registrada:

- Inicialización del pipeline RAG
- Carga de documentos
- Fragmentación de documentos
- Preguntas procesadas (DEBUG)
- Chunks recuperados (DEBUG)
- Errores de procesamiento

**Ejemplo de log**:
```
Inicializando pipeline RAG...
Encontrados 1 archivo(s) .md
  ✓ Cargado: politicas_rrhh.md
Documentos fragmentados en 45 chunks
Pipeline RAG inicializado correctamente

[DEBUG] Pregunta original: ¿Cuáles son los valores?
[DEBUG] Pregunta mejorada: ¿Cuáles son los valores? valores valores fundamentales principios misión y valores
[DEBUG] Chunks recuperados: 8
  Chunk 1 [Sección: Valores de TechCorp]: Los valores fundamentales de TechCorp...
```

## Ejecución

### Desarrollo

```bash
cd backend
python main.py
```

O con uvicorn directamente:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Flags**:
- `--reload`: Recarga automática en cambios de código
- `--host 0.0.0.0`: Escucha en todas las interfaces
- `--port 8000`: Puerto del servidor

### Producción

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

**Recomendaciones**:
- Usar Gunicorn con workers múltiples
- Configurar reverse proxy (Nginx)
- Implementar logging estructurado
- Configurar variables de entorno en servidor

## Documentación Automática

FastAPI genera automáticamente:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI JSON**: `http://localhost:8000/openapi.json`

## Variables de Entorno

**Archivo `.env`** (NO subir a Git):

```env
GEMINI_API_KEY=tu_api_key_aqui
```

**Importante**: 
- El archivo `.env` debe estar en la raíz del proyecto
- Nunca subir este archivo al repositorio
- Usar variables de entorno del sistema en producción

## Dependencias

Ver `requirements.txt` para lista completa. Dependencias principales:

- `fastapi`: Framework web
- `uvicorn`: Servidor ASGI
- `langchain`: Orquestación RAG
- `langchain-google-genai`: Integración Gemini
- `chromadb`: Vector store
- `python-dotenv`: Variables de entorno
- `pydantic`: Validación de datos
