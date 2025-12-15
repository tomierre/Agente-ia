# Sistema RAG TechCorp

Sistema de Retrieval-Augmented Generation (RAG) para asistente de RR.HH. de TechCorp, implementado con FastAPI (backend) y React + Vite (frontend).

## Stack Tecnológico

- **Backend**: Python 3.10+ con FastAPI
- **Orquestación RAG**: LangChain
- **Modelo LLM**: gemini-2.0-flash-exp
- **Vector Store**: ChromaDB (Persistente en `/chroma_db`)
- **Frontend**: React con Vite
- **Embeddings**: GoogleEmbeddings

## Estructura del Proyecto

```
Agente-ia/
├── backend/              # Backend FastAPI
│   ├── main.py          # App FastAPI con endpoint /api/chat
│   ├── rag_pipeline.py  # Pipeline RAG con LangChain
│   ├── config.py        # Configuración y variables de entorno
│   └── requirements.txt # Dependencias Python
├── frontend/            # Frontend React
│   ├── src/
│   │   ├── App.jsx      # Componente principal
│   │   ├── Chat.jsx     # Componente de chat
│   │   └── main.jsx     # Entry point
│   ├── package.json
│   └── vite.config.js
├── knowledge/           # Documentos fuente para RAG
│   └── politicas_rrhh.md
├── chroma_db/          # Persistencia de ChromaDB (gitignored)
└── .env                # Variables de entorno (gitignored)
```

## Instalación

### Backend

1. Crear entorno virtual (recomendado):
```bash
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

2. Instalar dependencias:
```bash
cd backend
pip install -r requirements.txt
```

3. Configurar variables de entorno:
```bash
# Crear archivo .env en la raíz del proyecto
cp .env.example .env
# Editar .env y agregar tu GEMINI_API_KEY
```

### Frontend

1. Instalar dependencias:
```bash
cd frontend
npm install
```

## Uso

### Iniciar Backend

```bash
cd backend
python main.py
# O con uvicorn directamente:
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

El backend estará disponible en `http://localhost:8000`

### Iniciar Frontend

```bash
cd frontend
npm run dev
```

El frontend estará disponible en `http://localhost:5173`

## Configuración RAG

- **Carga de datos**: Los documentos se cargan desde `/knowledge` usando DirectoryLoader
- **Fragmentación**: RecursiveCharacterTextSplitter con `chunk_size=1000` y `chunk_overlap=200`
- **Recuperación**: Retriever devuelve los 4 fragmentos más relevantes (k=4)
- **Rol del agente**: "Asistente de Desarrollo de Proyectos TechCorp" (también conocido como "Asistente de RR.HH.")

## Reglas de Interacción

- El agente responde estrictamente basándose en el contexto RAG
- Si la información no está en el contexto, responde: "No tengo esa información en las reglas de proyecto de TechCorp."
- El MVP no implementa memoria de conversación (cada pregunta es independiente)

## API Endpoints

### POST /api/chat

Envía un mensaje al asistente y recibe una respuesta basada en RAG.

**Request:**
```json
{
  "message": "¿Cuáles son las políticas de vacaciones?"
}
```

**Response:**
```json
{
  "response": "Según las políticas de TechCorp..."
}
```

## Desarrollo

### Agregar Documentos

Coloca archivos `.md` en la carpeta `/knowledge`. Al reiniciar el backend, se cargarán y fragmentarán automáticamente.

### Modificar Configuración RAG

Edita `backend/rag_pipeline.py` para ajustar:
- Tamaño de chunks (`chunk_size`, `chunk_overlap`)
- Número de fragmentos recuperados (`k`)
- Modelo LLM
- Prompt template

## Notas

- ChromaDB persiste los vectores en `/chroma_db` entre reinicios
- El archivo `.env` debe contener `GEMINI_API_KEY` y no debe subirse a git
- CORS está configurado para permitir peticiones desde `localhost:5173` y `localhost:3000`

## Licencia

TechCorp - 2024
