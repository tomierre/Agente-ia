# Arquitectura del Sistema

## Visión General

El sistema RAG TechCorp sigue una arquitectura cliente-servidor con separación clara entre frontend y backend, comunicándose a través de una API REST.

## Diagrama de Arquitectura

```mermaid
graph TB
    A[Usuario] -->|HTTP POST| B[Frontend React]
    B -->|JSON Request| C[FastAPI Backend]
    C -->|Query| D[RAG Pipeline]
    D -->|Embedding| E[ChromaDB Vector Store]
    D -->|Retrieve| F[Knowledge Base]
    D -->|Generate| G[Google Gemini LLM]
    G -->|Response| D
    D -->|JSON Response| C
    C -->|JSON Response| B
    B -->|Render| A
```

## Componentes Principales

### 1. Frontend (React + Vite)

**Ubicación**: `/frontend`

- **Framework**: React 18.2.0
- **Build Tool**: Vite 5.0.8
- **Puerto**: 5173 (desarrollo) o 5174
- **Responsabilidades**:
  - Interfaz de usuario interactiva
  - Gestión de estado de conversación
  - Efectos visuales (typing effect, animaciones)
  - Renderizado de Markdown
  - Sugerencias contextuales

### 2. Backend (FastAPI)

**Ubicación**: `/backend`

- **Framework**: FastAPI 0.104.0+
- **Puerto**: 8000
- **Responsabilidades**:
  - API REST endpoint `/api/chat`
  - Procesamiento de consultas RAG
  - Gestión de historial de conversación
  - Generación de sugerencias contextuales
  - Configuración CORS

### 3. Pipeline RAG

**Ubicación**: `/backend/rag_pipeline.py`

- **Framework**: LangChain 0.3.0+
- **Responsabilidades**:
  - Carga y fragmentación de documentos
  - Generación de embeddings
  - Recuperación semántica (MMR)
  - Generación de respuestas con contexto
  - Generación de sugerencias contextuales

### 4. Vector Store (ChromaDB)

**Ubicación**: `/chroma_db`

- **Tipo**: Base de datos vectorial persistente
- **Responsabilidades**:
  - Almacenamiento de embeddings
  - Búsqueda semántica eficiente
  - Persistencia entre reinicios

### 5. Knowledge Base

**Ubicación**: `/knowledge`

- **Formato**: Archivos Markdown (.md)
- **Contenido**: Políticas de RR.HH. de TechCorp
- **Procesamiento**: Carga automática al iniciar el backend

## Flujo de Datos

### Proceso de Consulta

1. **Usuario envía pregunta** → Frontend captura input
2. **Frontend prepara request** → Incluye mensaje e historial de conversación
3. **Request HTTP POST** → `/api/chat` en backend
4. **Backend procesa** → Llama a `query_rag()`
5. **RAG Pipeline**:
   - Expande términos de la consulta
   - Genera embedding de la pregunta
   - Busca documentos relevantes en ChromaDB (MMR)
   - Construye contexto con chunks recuperados
   - Genera respuesta con Gemini LLM
6. **Generación de sugerencias** → `generate_contextual_suggestions()`
7. **Response JSON** → Backend devuelve respuesta y sugerencias
8. **Frontend renderiza** → Muestra respuesta con efecto de escritura
9. **Sugerencias contextuales** → Aparecen después de la respuesta

### Proceso de Inicialización

1. **Backend inicia** → `startup_event()` en FastAPI
2. **Carga documentos** → `initialize_rag_pipeline()`
3. **Fragmentación** → `RecursiveCharacterTextSplitter`
4. **Generación de embeddings** → GoogleGenerativeAIEmbeddings
5. **Creación de vector store** → ChromaDB desde documentos
6. **Configuración de retriever** → MMR con parámetros optimizados
7. **Sistema listo** → API disponible para consultas

## Patrones de Diseño

### 1. Separación de Responsabilidades

- **Frontend**: Solo UI y comunicación con API
- **Backend**: Lógica de negocio y procesamiento RAG
- **Pipeline**: Operaciones específicas de RAG

### 2. Singleton para Pipeline

El pipeline RAG se inicializa una vez al arrancar el backend y se reutiliza en todas las consultas, optimizando recursos.

### 3. Estado Global en Frontend

React maneja el estado de la conversación localmente, enviando solo el historial necesario al backend.

### 4. Persistencia de Vectores

ChromaDB mantiene los embeddings entre reinicios, evitando regenerarlos en cada inicio.

## Comunicación Frontend-Backend

### Request Format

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

### Response Format

```json
{
  "response": "Según las políticas de TechCorp...",
  "suggestions": [
    "¿Cómo se solicitan las vacaciones?",
    "¿Cuántos días de vacaciones tengo?",
    "¿Puedo acumular vacaciones?"
  ]
}
```

## Configuración CORS

El backend está configurado para aceptar peticiones desde:
- `http://localhost:5173`
- `http://localhost:5174`
- `http://localhost:3000`
- `http://127.0.0.1:5173`
- `http://127.0.0.1:5174`

## Escalabilidad

### Actual

- **Backend**: Servidor único con FastAPI
- **Vector Store**: ChromaDB local
- **LLM**: Google Gemini API (externa)

### Posibles Mejoras

- Implementar caché de respuestas frecuentes
- Múltiples workers de FastAPI con Gunicorn
- ChromaDB distribuido para producción
- Rate limiting en API
- Logging y monitoreo estructurado
