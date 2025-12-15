# Pipeline RAG - Detalles Técnicos

## Visión General

El pipeline RAG (Retrieval-Augmented Generation) es el núcleo del sistema. Combina recuperación semántica de documentos con generación de texto usando un LLM, garantizando que las respuestas estén basadas en el conocimiento almacenado.

## Arquitectura del Pipeline

```mermaid
graph LR
    A[Documentos Markdown] -->|Carga| B[TextLoader]
    B -->|Fragmentación| C[RecursiveCharacterTextSplitter]
    C -->|Embeddings| D[GoogleGenerativeAIEmbeddings]
    D -->|Almacenamiento| E[ChromaDB]
    F[Consulta Usuario] -->|Embedding| D
    D -->|Búsqueda| E
    E -->|Chunks Relevantes| G[Retriever MMR]
    G -->|Contexto| H[Prompt Template]
    H -->|Generación| I[Gemini LLM]
    I -->|Respuesta| J[Usuario]
```

## Componentes del Pipeline

### 1. Carga de Documentos

**Función**: `initialize_rag_pipeline()`

**Proceso**:
1. Busca archivos `.md` en `/knowledge`
2. Carga cada archivo con `TextLoader`
3. Combina todos los documentos

**Código**:
```python
md_files = list(knowledge_path.glob("**/*.md"))
for md_file in md_files:
    loader = TextLoader(str(md_file), encoding='utf-8')
    docs = loader.load()
    documents.extend(docs)
```

**Ventajas de TextLoader**:
- Simple y directo
- No requiere dependencias adicionales
- Soporte UTF-8 nativo

### 2. Fragmentación de Documentos

**Herramienta**: `RecursiveCharacterTextSplitter`

**Parámetros Configurados**:
- `chunk_size`: 600 caracteres
- `chunk_overlap`: 100 caracteres
- `separators`: Prioriza estructura Markdown

**Separadores (en orden de prioridad)**:
1. `"\n## "` - Headers principales
2. `"\n### "` - Subheaders
3. `"\n\n"` - Párrafos
4. `"\n"` - Líneas
5. `". "` - Oraciones
6. `" "` - Palabras
7. `""` - Caracteres

**Razón de los Parámetros**:
- **600 caracteres**: Balance entre contexto y precisión
- **100 caracteres overlap**: Mantiene contexto entre chunks
- **Separadores Markdown**: Respeta estructura del documento

**Metadata Agregada**:
- `section`: Nombre de la sección (extraído de headers)
- `chunk_index`: Índice del chunk

### 3. Generación de Embeddings

**Modelo**: `models/embedding-001` (Google)

**Características**:
- Embeddings de 768 dimensiones
- Optimizado para español
- API de Google Generative AI

**Proceso**:
```python
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/embedding-001",
    google_api_key=GEMINI_API_KEY
)
```

### 4. Almacenamiento Vectorial

**Base de datos**: ChromaDB

**Ubicación**: `/chroma_db`

**Características**:
- Persistente entre reinicios
- Búsqueda semántica eficiente
- Metadata asociada a cada vector

**Creación**:
```python
vectorstore = Chroma.from_documents(
    documents=splits,
    embedding=embeddings,
    persist_directory=str(CHROMA_DB_DIR)
)
```

### 5. Retriever - Maximum Marginal Relevance (MMR)

**Tipo**: MMR (Maximum Marginal Relevance)

**Configuración**:
```python
retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 8,              # Chunks a retornar
        "fetch_k": 20,       # Candidatos a considerar
        "lambda_mult": 0.5   # Balance relevancia/diversidad
    }
)
```

**Parámetros Explicados**:
- **k=8**: Retorna 8 chunks más relevantes
- **fetch_k=20**: Considera 20 candidatos para MMR
- **lambda_mult=0.5**: Balance entre relevancia (1.0) y diversidad (0.0)

**Ventajas de MMR**:
- Evita chunks redundantes
- Mejora diversidad de información
- Mantiene relevancia alta

### 6. Prompt Template

**Rol del Asistente**: "Asistente de Desarrollo de Proyectos TechCorp"

**Características del Prompt**:
- Instrucciones claras sobre comportamiento
- Adaptación a tipo de pregunta (lista vs. detalle)
- Formato Markdown requerido
- Manejo de casos sin información

**Estructura**:
1. **Rol y contexto**
2. **Instrucciones de comportamiento**
3. **Reglas de formato**
4. **Ejemplo de formato**
5. **Contexto recuperado**
6. **Pregunta del usuario**

### 7. Chain de QA

**Tipo**: `RetrievalQA` con `chain_type="stuff"`

**Configuración**:
```python
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    chain_type="stuff",
    retriever=retriever,
    return_source_documents=True,
    chain_type_kwargs={"prompt": PROMPT}
)
```

**chain_type="stuff"**:
- Combina todos los chunks en un solo contexto
- Eficiente para documentos pequeños/medianos
- Mejor calidad de respuesta

## Procesamiento de Consultas

### Función: query_rag()

**Parámetros**:
- `question`: Pregunta del usuario
- `conversation_history`: Historial de conversación (opcional)

**Proceso Detallado**:

#### 1. Expansión de Términos

**Objetivo**: Mejorar recuperación cuando usuario usa términos diferentes

**Mapeo de términos**:
```python
query_expansions = {
    "valor": ["valores", "valores fundamentales", "principios"],
    "proceso de selección": ["proceso selección", "contratación"],
    "selección": ["proceso selección", "contratación", "reclutamiento"],
    "requisitos": ["requisitos generales", "requisitos contratación"],
    "vacaciones": ["políticas vacaciones", "días hábiles", "licencias"],
    "evaluación": ["evaluación desempeño", "políticas evaluación"]
}
```

#### 2. Mejora con Historial

**Uso del historial**:
- Toma últimas 2 interacciones
- Extrae términos relacionados
- Agrega contexto a la query

**Código**:
```python
if conversation_history:
    history_text = " ".join([msg.get("content", "") for msg in conversation_history[-2:]])
    if any(word in history_text.lower() for word in ["valor", "proceso", "requisito"]):
        enhanced_question = f"{question} {history_text[:100]}"
```

#### 3. Recuperación de Documentos

**Proceso**:
1. Genera embedding de pregunta mejorada
2. Busca en ChromaDB usando MMR
3. Retorna 8 chunks más relevantes

**Debug**:
```python
print(f"[DEBUG] Chunks recuperados: {len(relevant_docs)}")
for i, doc in enumerate(relevant_docs[:3]):
    preview = doc.page_content[:150]
    section = doc.metadata.get("section", "N/A")
    print(f"  Chunk {i+1} [Sección: {section}]: {preview}...")
```

#### 4. Extracción de Keywords

**Función**: `extract_keywords()`

**Keywords detectadas**:
- `SOLO_LISTA`: Para preguntas que piden solo listar
- `DETALLES`: Para preguntas que piden detalles
- `VALORES`: Relacionado con valores
- `PROCESO`: Relacionado con procesos

**Uso**:
```python
if "SOLO_LISTA" in keywords:
    question_with_instruction = f"{question} [IMPORTANTE: Responde SOLO con una lista...]"
```

#### 5. Ejecución del Chain

**Proceso**:
1. Construye contexto con chunks recuperados
2. Formatea prompt con contexto y pregunta
3. Envía a Gemini LLM
4. Recibe respuesta generada

#### 6. Validación de Respuesta

**Verificaciones**:
- Respuesta no vacía
- Respuesta tiene longitud mínima
- Respuesta no es genérica "no tengo info"

**Manejo de "No tengo información"**:
```python
if "No tengo esa información" in response:
    # Verifica si realmente hay contenido relevante
    # Si hay, extrae información directamente
    # Si no hay, retorna mensaje estándar
```

**Extracción directa**:
Si el LLM dice "no tengo info" pero hay chunks relevantes:
1. Extrae contenido de chunks
2. Usa LLM para resumir contexto
3. Retorna resumen

## Generación de Sugerencias Contextuales

### Función: generate_contextual_suggestions()

**Parámetros**:
- `response`: Respuesta del asistente
- `question`: Pregunta original

**Proceso**:

#### 1. Prompt para Sugerencias

```python
suggestion_prompt = f"""Basándote en la siguiente conversación...
Pregunta del usuario: {question}
Respuesta del asistente: {response[:300]}...
Genera preguntas de seguimiento que:
1. Profundicen en el tema mencionado
2. Pidan detalles específicos
3. Explore aspectos relacionados
"""
```

#### 2. Generación con LLM

```python
result = llm.invoke(suggestion_prompt)
```

#### 3. Parsing de Sugerencias

**Proceso**:
1. Divide respuesta por líneas
2. Limpia viñetas y números
3. Valida longitud (10-100 caracteres)
4. Asegura formato de pregunta (`?`)
5. Capitaliza primera letra

**Código**:
```python
for line in suggestions_text.split('\n'):
    line = line.lstrip('- •*1234567890. ').strip()
    if line and len(line) > 10 and len(line) < 100:
        if not line.endswith('?'):
            line = line.rstrip('.') + '?'
        if line[0].islower():
            line = line[0].upper() + line[1:]
        suggestions.append(line)
```

#### 4. Fallback

Si falla la generación con LLM:
- Usa sugerencias por defecto basadas en keywords
- Mapea términos a preguntas comunes

## Optimizaciones Implementadas

### 1. Query Expansion

Mejora recuperación cuando usuario usa sinónimos o términos diferentes.

### 2. Contexto de Conversación

Usa historial para mejorar comprensión de preguntas de seguimiento.

### 3. Validación de Respuestas

Evita respuestas genéricas cuando hay información disponible.

### 4. Metadata en Chunks

Facilita debugging y mejora recuperación por sección.

### 5. MMR para Diversidad

Evita chunks redundantes y mejora cobertura de información.

## Configuración del LLM

**Modelo**: `gemini-2.0-flash-exp`

**Parámetros**:
```python
llm = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash-exp",
    google_api_key=GEMINI_API_KEY,
    temperature=0.7
)
```

**Temperature 0.7**:
- Balance entre creatividad y precisión
- Suficiente para respuestas naturales
- Mantiene fidelidad al contexto

## Persistencia

### ChromaDB

**Ventajas**:
- Persiste entre reinicios
- No requiere regenerar embeddings
- Búsqueda rápida

**Estructura**:
- `/chroma_db/chroma.sqlite3`: Base de datos SQLite
- `/chroma_db/`: Archivos de índices y metadata

### Reinicialización

Si se agregan nuevos documentos:
1. ChromaDB se recrea automáticamente
2. Embeddings se regeneran
3. Índices se reconstruyen

## Debugging

### Logs Disponibles

- Inicialización del pipeline
- Carga de documentos
- Fragmentación
- Preguntas procesadas
- Chunks recuperados
- Errores de procesamiento

### Información de Debug

Cada consulta muestra:
- Pregunta original
- Pregunta mejorada
- Número de chunks recuperados
- Preview de chunks (primeros 3)
- Sección de cada chunk

## Limitaciones Actuales

1. **Chunk Size Fijo**: 600 caracteres puede no ser óptimo para todos los documentos
2. **Sin Re-ranking**: No hay re-ranking de chunks después de recuperación
3. **Sin Caché**: Cada consulta genera nueva respuesta
4. **Un Solo Modelo**: No hay fallback a otros LLMs

## Mejoras Futuras

1. **Chunk Size Dinámico**: Ajustar según tipo de documento
2. **Re-ranking**: Usar modelo de re-ranking para mejorar relevancia
3. **Caché**: Implementar caché de respuestas frecuentes
4. **Múltiples Modelos**: Fallback a otros LLMs si Gemini falla
5. **Fine-tuning**: Fine-tuning del prompt según feedback
