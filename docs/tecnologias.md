# Stack Tecnológico

## Resumen Ejecutivo

El sistema utiliza tecnologías modernas y ampliamente adoptadas en el ecosistema de desarrollo de aplicaciones con IA, priorizando la facilidad de desarrollo, mantenimiento y escalabilidad.

## Backend

### Python 3.10+

**Versión mínima**: Python 3.10

**Razón de elección**: 
- Sintaxis moderna y tipado estático opcional
- Amplio ecosistema de librerías para IA/ML
- Excelente soporte para async/await

### FastAPI 0.104.0+

**Framework web asíncrono**

**Características utilizadas**:
- Endpoints REST con decoradores
- Validación automática con Pydantic
- Documentación automática (Swagger/OpenAPI)
- CORS middleware
- Event handlers (startup)

**Ventajas**:
- Alto rendimiento (comparable a Node.js)
- Validación automática de tipos
- Documentación interactiva incluida

### LangChain 0.3.0+

**Framework de orquestación LLM**

**Módulos utilizados**:
- `langchain.chains.RetrievalQA`: Chain para QA con RAG
- `langchain_google_genai`: Integración con Google Gemini
- `langchain_community`: Componentes adicionales
- `langchain_text_splitters`: Fragmentación de documentos
- `langchain_core`: Componentes base (prompts, documents)

**Ventajas**:
- Abstracción de complejidad de RAG
- Integración fácil con múltiples LLMs
- Componentes modulares y reutilizables

### ChromaDB 0.4.0+

**Base de datos vectorial**

**Características utilizadas**:
- Almacenamiento persistente de embeddings
- Búsqueda semántica eficiente
- MMR (Maximum Marginal Relevance)

**Ventajas**:
- Ligera y fácil de usar
- Persistencia local sin servidor externo
- Optimizada para búsqueda semántica

### Google Generative AI

**Modelos utilizados**:
- **LLM**: `gemini-2.0-flash-exp`
- **Embeddings**: `models/embedding-001`

**Características**:
- Generación de texto de alta calidad
- Embeddings semánticos precisos
- API REST fácil de integrar

### python-dotenv 1.0.0+

**Gestión de variables de entorno**

**Uso**: Carga de `GEMINI_API_KEY` desde archivo `.env`

### Pydantic 2.5.0+

**Validación de datos**

**Uso**: Modelos de request/response en FastAPI

## Frontend

### React 18.2.0

**Framework de UI**

**Características utilizadas**:
- Hooks (useState, useEffect, useRef)
- Componentes funcionales
- Renderizado condicional
- Gestión de estado local

**Ventajas**:
- Ecosistema maduro
- Gran comunidad y documentación
- Reutilización de componentes

### Vite 5.0.8

**Build tool y dev server**

**Características utilizadas**:
- Hot Module Replacement (HMR)
- Build optimizado para producción
- Configuración mínima

**Ventajas**:
- Inicio rápido del servidor de desarrollo
- Builds rápidos
- Soporte nativo para ES modules

### React Markdown 10.1.0

**Renderizado de Markdown**

**Uso**: Mostrar respuestas del asistente con formato Markdown

**Características**:
- Renderizado seguro de Markdown
- Soporte completo de sintaxis Markdown
- Estilizado personalizable

## Procesamiento de Texto

### RecursiveCharacterTextSplitter

**Fragmentación inteligente de documentos**

**Parámetros configurados**:
- `chunk_size`: 600 caracteres
- `chunk_overlap`: 100 caracteres
- `separators`: Prioriza estructura Markdown

**Ventajas**:
- Respeta estructura de documentos
- Overlap para mantener contexto
- Separadores personalizados

## Almacenamiento

### ChromaDB (Persistente)

**Ubicación**: `/chroma_db`

**Datos almacenados**:
- Embeddings de chunks de documentos
- Metadata de chunks (sección, índice)
- Índices para búsqueda rápida

**Formato**: Base de datos local SQLite con extensiones vectoriales

## Desarrollo y Herramientas

### Git

**Control de versiones**

**Repositorio**: https://github.com/tomierre/LLM-RRH.git

### .gitignore

**Archivos excluidos**:
- `.env` (variables de entorno)
- `chroma_db/` (base de datos vectorial)
- `node_modules/` (dependencias frontend)
- `__pycache__/` (caché Python)
- `*.pyc` (bytecode Python)

## Comparación con Alternativas

### ¿Por qué FastAPI sobre Flask/Django?

- **FastAPI**: Async nativo, mejor rendimiento, validación automática
- **Flask**: Más simple pero síncrono
- **Django**: Más pesado para APIs simples

### ¿Por qué ChromaDB sobre Pinecone/Weaviate?

- **ChromaDB**: Local, sin costo adicional, suficiente para MVP
- **Pinecone**: Servicio gestionado, requiere pago
- **Weaviate**: Más complejo, requiere servidor dedicado

### ¿Por qué Google Gemini sobre OpenAI GPT?

- **Gemini**: API gratuita con límites generosos
- **OpenAI**: Requiere pago desde el inicio
- **Gemini**: Integración nativa con LangChain

## Versiones Específicas

### Backend Dependencies

```
fastapi>=0.104.0
uvicorn[standard]>=0.24.0
langchain>=0.3.0
langchain-google-genai>=2.0.0
langchain-community>=0.3.0
chromadb>=0.4.0
python-dotenv>=1.0.0
pydantic>=2.5.0
```

### Frontend Dependencies

```json
{
  "react": "^18.2.0",
  "react-dom": "^18.2.0",
  "react-markdown": "^10.1.0",
  "vite": "^5.0.8"
}
```

## Requisitos del Sistema

### Backend

- Python 3.10 o superior
- 2GB RAM mínimo (4GB recomendado)
- Conexión a internet (para API de Gemini)

### Frontend

- Node.js 16+ o superior
- NPM 8+ o superior
- Navegador moderno (Chrome, Firefox, Safari, Edge)

## Licencias

Todas las tecnologías utilizadas son de código abierto o tienen planes gratuitos disponibles para desarrollo y pruebas.
