"""Pipeline RAG con LangChain, ChromaDB y Gemini."""
import os
from pathlib import Path
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import PromptTemplate
from langchain_core.documents import Document
from config import GEMINI_API_KEY, KNOWLEDGE_DIR, CHROMA_DB_DIR

# Configurar API key para Google
os.environ["GOOGLE_API_KEY"] = GEMINI_API_KEY

# Inicializar embeddings de Google
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    google_api_key=GEMINI_API_KEY
)

# Inicializar LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash-exp",  # Nota: Si gemini-2.5-flash no está disponible, usar gemini-2.0-flash-exp o gemini-1.5-flash
    google_api_key=GEMINI_API_KEY,
    temperature=0.7
)

# Variable global para el retriever
retriever = None
qa_chain = None

# Función para detectar keywords en la pregunta
def extract_keywords(question: str) -> str:
    """Extrae palabras clave de la pregunta para mejorar el procesamiento."""
    question_lower = question.lower()
    keywords = []
    if any(w in question_lower for w in ["solo", "solamente", "listar", "nombrar"]):
        keywords.append("SOLO_LISTA")
    if any(w in question_lower for w in ["detalle", "detallar", "explicar"]):
        keywords.append("DETALLES")
    if "valor" in question_lower:
        keywords.append("VALORES")
    if "proceso" in question_lower or "selección" in question_lower:
        keywords.append("PROCESO")
    return ", ".join(keywords) if keywords else "GENERAL"


def initialize_rag_pipeline():
    """Inicializa el pipeline RAG: carga documentos, los fragmenta y crea el vector store."""
    global retriever, qa_chain
    
    print("Inicializando pipeline RAG...")
    
    # Cargar documentos desde /knowledge usando TextLoader (más simple, no requiere unstructured)
    documents = []
    knowledge_path = Path(KNOWLEDGE_DIR)
    
    # Buscar todos los archivos .md en el directorio knowledge
    md_files = list(knowledge_path.glob("**/*.md"))
    
    if not md_files:
        print(f"Advertencia: No se encontraron archivos .md en {KNOWLEDGE_DIR}")
    else:
        print(f"Encontrados {len(md_files)} archivo(s) .md")
        for md_file in md_files:
            try:
                loader = TextLoader(str(md_file), encoding='utf-8')
                docs = loader.load()
                documents.extend(docs)
                print(f"  ✓ Cargado: {md_file.name}")
            except Exception as e:
                print(f"  ✗ Error cargando {md_file.name}: {e}")
    
    if not documents:
        print(f"Advertencia: No se encontraron documentos en {KNOWLEDGE_DIR}")
        # Crear un documento vacío para evitar errores
        documents = [Document(page_content="", metadata={})]
    
    # Fragmentar documentos respetando la estructura de markdown
    # Usar separadores que respeten headers y secciones
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,  # Chunks más pequeños y específicos
        chunk_overlap=100,  # Overlap moderado
        separators=[
            "\n## ",  # Headers principales (##)
            "\n### ",  # Subheaders (###)
            "\n\n",  # Párrafos
            "\n",  # Líneas
            ". ",  # Oraciones
            " ",  # Palabras
            ""  # Caracteres
        ],
        length_function=len,
    )
    splits = text_splitter.split_documents(documents)
    
    # Agregar metadata útil a cada chunk para mejor recuperación
    for i, split in enumerate(splits):
        # Extraer sección del contenido si es posible
        content = split.page_content
        if "##" in content:
            # Intentar extraer el header principal
            lines = content.split("\n")
            for line in lines[:5]:  # Buscar en las primeras líneas
                if line.startswith("##"):
                    split.metadata["section"] = line.replace("#", "").strip()
                    break
        split.metadata["chunk_index"] = i
    
    print(f"Documentos fragmentados en {len(splits)} chunks")
    
    # Crear o cargar vector store persistente
    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=embeddings,
        persist_directory=str(CHROMA_DB_DIR)
    )
    
    # Crear retriever mejorado con múltiples estrategias
    # Usar MMR (Maximum Marginal Relevance) para diversidad + relevancia
    retriever = vectorstore.as_retriever(
        search_type="mmr",  # Maximum Marginal Relevance para mejor diversidad
        search_kwargs={
            "k": 8,  # Recuperar más chunks inicialmente
            "fetch_k": 20,  # Considerar más candidatos para MMR
            "lambda_mult": 0.5  # Balance entre relevancia (1.0) y diversidad (0.0)
        }
    )
    
    # Crear prompt template mejorado para manejar preguntas generales y específicas
    prompt_template = """Eres un Asistente de Desarrollo de Proyectos TechCorp (también conocido como Asistente de RR.HH.).

INSTRUCCIONES:
1. Responde ÚNICAMENTE basándote en el contexto proporcionado a continuación.
2. **ADAPTA TU RESPUESTA AL TIPO DE PREGUNTA**:
   - Si te piden "listar", "nombrar", "solo los valores/nombres" → Proporciona SOLO la lista/nombres SIN descripciones.
   - Si te piden "detalles", "detallar", "explicar", "cómo es" → Proporciona información completa y detallada.
   - Si la pregunta es general (ej: "dame los valores", "proceso de selección") → Proporciona información completa y útil.
3. Si el contexto contiene información relevante, DEBES proporcionarla. Busca en TODO el contexto, no solo en una parte.
4. Si el contexto menciona pasos, listas, o procesos numerados, inclúyelos en tu respuesta.
5. NO digas "No tengo esa información" si el contexto contiene CUALQUIER información relacionada, aunque sea en diferentes partes del contexto.
6. SOLO responde "No tengo esa información en las reglas de proyecto de TechCorp." si el contexto NO contiene NINGUNA información relacionada.
7. **IMPORTANTE**: Si la pregunta es sobre algo específico (valores, proceso de selección, requisitos, etc.), busca esa información en el contexto y proporciona una respuesta completa.

**FORMATO DE RESPUESTA (CRÍTICO):**
- Usa **Markdown** para formatear tus respuestas de forma clara y profesional.
- Para listas, usa siempre el formato de Markdown con guiones (`-`) o números (`1.`, `2.`, etc.).
- Cada ítem de la lista debe estar en una línea separada.
- Usa **negritas** (`**texto**`) para resaltar términos importantes, títulos de secciones, o conceptos clave.
- Si hay múltiples secciones, sepáralas con líneas en blanco.
- Mantén un formato consistente: siempre usa el mismo estilo de listas (guiones `-`) a menos que sea una lista numerada de pasos.
- NO uses asteriscos (`*`) para listas, usa guiones (`-`).

Ejemplo de formato correcto:
**Valores de TechCorp:**
- **Innovación**: Fomentamos la creatividad...
- **Colaboración**: Trabajamos en equipo...

Contexto proporcionado:
{context}

Pregunta del usuario: {question}

Analiza el contexto completo y proporciona una respuesta útil, precisa y bien formateada en Markdown basada en la información disponible.

Respuesta (en formato Markdown):"""
    
    PROMPT = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )
    
    # Crear chain de QA
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True,
        chain_type_kwargs={"prompt": PROMPT}
    )
    
    print("Pipeline RAG inicializado correctamente")


def query_rag(question: str, conversation_history: list = None) -> str:
    """
    Procesa una pregunta usando el pipeline RAG.
    
    Args:
        question: La pregunta del usuario
        conversation_history: Historial de conversación para contexto
        
    Returns:
        Respuesta basada en el contexto RAG o mensaje estándar si no hay contexto
    """
    global qa_chain, retriever
    
    if qa_chain is None:
        raise RuntimeError("Pipeline RAG no inicializado. Llama a initialize_rag_pipeline() primero.")
    
    try:
        # Normalizar y mejorar la pregunta para mejor recuperación
        question_lower = question.lower()
        
        # Expandir términos clave para mejorar la búsqueda semántica
        # Esto ayuda cuando el usuario usa términos diferentes a los del documento
        query_expansions = {
            "valor": ["valores", "valores fundamentales", "principios", "misión y valores"],
            "proceso de selección": ["proceso selección", "contratación", "reclutamiento", "selección personal"],
            "selección": ["proceso selección", "contratación", "reclutamiento"],
            "requisitos": ["requisitos generales", "requisitos", "requisitos contratación"],
            "vacaciones": ["políticas vacaciones", "días hábiles", "licencias"],
            "evaluación": ["evaluación desempeño", "políticas evaluación", "revisión desempeño"]
        }
        
        enhanced_question = question
        for key, expansions in query_expansions.items():
            if key in question_lower:
                # Agregar términos relacionados para mejorar la búsqueda
                enhanced_question = f"{question} {' '.join(expansions)}"
                break
        
        # Si hay historial, usar contexto para mejorar la query
        if conversation_history:
            history_text = " ".join([msg.get("content", "") for msg in conversation_history[-2:]])  # Últimas 2 interacciones
            # Si el historial menciona algo relacionado, agregarlo al contexto de búsqueda
            if any(word in history_text.lower() for word in ["valor", "proceso", "requisito", "vacación"]):
                enhanced_question = f"{question} {history_text[:100]}"  # Agregar contexto limitado
        
        # Primero, recuperar documentos relevantes usando la pregunta mejorada
        relevant_docs = retriever.get_relevant_documents(enhanced_question)
        
        # Debug: mostrar qué chunks se están recuperando
        print(f"\n[DEBUG] Pregunta original: {question}")
        print(f"[DEBUG] Pregunta mejorada: {enhanced_question}")
        print(f"[DEBUG] Chunks recuperados: {len(relevant_docs)}")
        for i, doc in enumerate(relevant_docs[:3]):  # Mostrar los primeros 3
            preview = doc.page_content[:150].replace('\n', ' ')
            section = doc.metadata.get("section", "N/A")
            print(f"  Chunk {i+1} [Sección: {section}]: {preview}...")
        
        # Extraer keywords de la pregunta
        keywords = extract_keywords(question)
        
        # Ejecutar query con la pregunta mejorada
        # Necesitamos pasar los keywords al prompt, pero RetrievalQA no lo soporta directamente
        # Vamos a modificar la pregunta para incluir las instrucciones
        if "SOLO_LISTA" in keywords:
            question_with_instruction = f"{question} [IMPORTANTE: Responde SOLO con una lista de nombres, sin descripciones adicionales]"
        else:
            question_with_instruction = question
        
        result = qa_chain.invoke({"query": question_with_instruction})
        
        # Verificar si hay documentos fuente
        source_docs = result.get("source_documents", [])
        
        # Obtener respuesta
        response = result.get("result", "").strip()
        question_lower = question.lower()  # Definir aquí para usar después
        
        # Verificar si la respuesta es válida
        # Si el modelo dice "no tengo información" pero hay chunks relevantes, verificar si realmente hay info
        if "No tengo esa información" in response:
            # Verificar si los chunks recuperados tienen información relevante
            question_keywords = set(question_lower.split())
            relevant_content = False
            
            for doc in relevant_docs[:4]:  # Revisar los primeros 4 chunks
                doc_lower = doc.page_content.lower()
                # Si el chunk contiene palabras clave de la pregunta, es relevante
                if any(keyword in doc_lower for keyword in question_keywords if len(keyword) > 3):
                    # Verificar también términos relacionados
                    related_terms = {
                        "valor": ["innovación", "colaboración", "excelencia", "integridad"],
                        "proceso": ["selección", "recepción", "evaluación", "entrevista", "oferta"],
                        "selección": ["proceso", "cvs", "entrevista", "oferta"],
                        "requisito": ["experiencia", "conocimiento", "capacidad", "compromiso"]
                    }
                    
                    for key, terms in related_terms.items():
                        if key in question_lower:
                            if any(term in doc_lower for term in terms):
                                relevant_content = True
                                break
                    if relevant_content:
                        break
            
            if relevant_content and len(relevant_docs) > 0:
                # Hay contenido relevante, extraer información directamente
                print("[DEBUG] Modelo dijo 'no tengo info' pero hay contenido relevante, extrayendo...")
                context_text = "\n\n".join([doc.page_content for doc in relevant_docs[:4]])
                # Usar el LLM para resumir el contexto relevante
                summary_prompt = f"""Basándote en el siguiente contexto sobre políticas de TechCorp, responde la pregunta del usuario de forma clara y completa:

Contexto:
{context_text[:2000]}

Pregunta: {question}

Respuesta:"""
                try:
                    summary_response = llm.invoke(summary_prompt)
                    if hasattr(summary_response, 'content'):
                        return summary_response.content
                    return str(summary_response)
                except:
                    # Si falla, devolver contexto directamente
                    return f"Según las políticas de TechCorp:\n\n{context_text[:800]}..."
        
        # Si no hay documentos fuente o están vacíos
        if not source_docs or all(doc.page_content.strip() == "" for doc in source_docs):
            if len(relevant_docs) > 0:
                # Hay chunks recuperados pero no en source_docs, usar esos
                context_text = "\n\n".join([doc.page_content for doc in relevant_docs[:3]])
                return f"Según las políticas de TechCorp:\n\n{context_text[:600]}..."
            print("[DEBUG] No se encontraron documentos fuente relevantes")
            return "No tengo esa información en las reglas de proyecto de TechCorp."
        
        # Si la respuesta está vacía o es muy corta
        if not response or len(response) < 10:
            if relevant_docs:
                context_text = "\n\n".join([doc.page_content for doc in relevant_docs[:3]])
                return f"Según las políticas de TechCorp:\n\n{context_text[:600]}..."
            return "No tengo esa información en las reglas de proyecto de TechCorp."
        
        return response
        
    except Exception as e:
        print(f"Error en query_rag: {e}")
        import traceback
        traceback.print_exc()
        return "No tengo esa información en las reglas de proyecto de TechCorp."


def generate_contextual_suggestions(response: str, question: str) -> list:
    """
    Genera sugerencias contextuales basadas en la respuesta y pregunta.
    
    Args:
        response: La respuesta del asistente
        question: La pregunta original del usuario
        
    Returns:
        Lista de 2-3 sugerencias de seguimiento relevantes
    """
    global llm
    
    if llm is None:
        return []
    
    try:
        # Prompt para generar sugerencias contextuales
        suggestion_prompt = f"""Basándote en la siguiente conversación sobre políticas de TechCorp, genera 2-3 preguntas de seguimiento relevantes y útiles.

Pregunta del usuario: {question}

Respuesta del asistente: {response[:300]}...

Genera preguntas de seguimiento que:
1. Profundicen en el tema mencionado
2. Pidan detalles específicos sobre lo mencionado
3. Explore aspectos relacionados pero no cubiertos

Responde SOLO con las preguntas, una por línea, sin numeración ni viñetas. Máximo 3 preguntas.
Ejemplo de formato:
¿Puedes detallar cada valor?
¿Cómo funciona el proceso de evaluación?
¿Cuáles son los requisitos para vacaciones?

Preguntas de seguimiento:"""

        result = llm.invoke(suggestion_prompt)
        
        # Extraer el contenido de la respuesta
        if hasattr(result, 'content'):
            suggestions_text = result.content
        else:
            suggestions_text = str(result)
        
        # Parsear las sugerencias (separar por líneas y limpiar)
        suggestions = []
        for line in suggestions_text.split('\n'):
            line = line.strip()
            # Limpiar viñetas, números, etc.
            line = line.lstrip('- •*1234567890. ').strip()
            if line and len(line) > 10 and len(line) < 100:  # Filtrar líneas válidas
                # Asegurar que empiece con mayúscula y termine con signo de interrogación
                if not line.endswith('?'):
                    line = line.rstrip('.') + '?'
                if line[0].islower():
                    line = line[0].upper() + line[1:]
                suggestions.append(line)
        
        # Limitar a 3 sugerencias máximo
        return suggestions[:3]
        
    except Exception as e:
        print(f"Error generando sugerencias contextuales: {e}")
        # Sugerencias por defecto basadas en keywords
        default_suggestions = []
        response_lower = response.lower()
        question_lower = question.lower()
        
        if "valor" in response_lower or "valor" in question_lower:
            default_suggestions.append("¿Puedes detallar cada valor?")
        if "proceso" in response_lower or "selección" in question_lower:
            default_suggestions.append("¿Cuáles son los requisitos generales?")
        if "vacación" in response_lower or "vacación" in question_lower:
            default_suggestions.append("¿Cómo se solicitan las vacaciones?")
        if "evaluación" in response_lower or "evaluación" in question_lower:
            default_suggestions.append("¿Cuáles son los criterios de evaluación?")
        
        return default_suggestions[:3]
