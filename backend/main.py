"""Backend FastAPI con endpoint /api/chat para el sistema RAG."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from rag_pipeline import initialize_rag_pipeline, query_rag, generate_contextual_suggestions

# Crear app FastAPI
app = FastAPI(title="TechCorp RAG API")

# Configurar CORS para permitir peticiones desde React
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # Vite default port
        "http://localhost:5174",  # Vite alternate port
        "http://localhost:3000",  # React default port
        "http://127.0.0.1:5173",  # IP alternativa
        "http://127.0.0.1:5174",  # IP alternativa
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Modelos Pydantic para request/response
class ChatRequest(BaseModel):
    message: str
    conversation_history: list = []  # Historial de conversación opcional


class ChatResponse(BaseModel):
    response: str


# Inicializar pipeline RAG al arrancar
@app.on_event("startup")
async def startup_event():
    """Inicializa el pipeline RAG al arrancar el servidor."""
    try:
        initialize_rag_pipeline()
    except Exception as e:
        print(f"Error al inicializar pipeline RAG: {e}")
        raise


@app.get("/")
async def root():
    """Endpoint raíz."""
    return {"message": "TechCorp RAG API está funcionando"}


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Endpoint para procesar mensajes del chat usando RAG.
    
    Args:
        request: Objeto con el mensaje del usuario
        
    Returns:
        Respuesta generada por el pipeline RAG
    """
    if not request.message or not request.message.strip():
        raise HTTPException(status_code=400, detail="El mensaje no puede estar vacío")
    
    try:
        # Usar historial de conversación si está disponible
        history = request.conversation_history if hasattr(request, 'conversation_history') else []
        response = query_rag(request.message, conversation_history=history)
        
        # Generar sugerencias contextuales basadas en la respuesta
        suggestions = generate_contextual_suggestions(response, request.message)
        
        return ChatResponse(response=response, suggestions=suggestions)
    except Exception as e:
        print(f"Error procesando mensaje: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Error al procesar el mensaje: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
