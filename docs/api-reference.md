# API Reference

## Base URL

```
http://localhost:8000
```

## Endpoints

### GET /

Endpoint de salud/raíz para verificar que la API está funcionando.

**Request**:
```
GET /
```

**Response**:
```json
{
  "message": "TechCorp RAG API está funcionando"
}
```

**Status Codes**:
- `200`: Éxito

---

### POST /api/chat

Endpoint principal para procesar mensajes del chat y obtener respuestas del asistente RAG.

**Request**:
```
POST /api/chat
Content-Type: application/json
```

**Request Body**:
```json
{
  "message": "¿Cuáles son las políticas de vacaciones?",
  "conversation_history": [
    {
      "role": "user",
      "content": "Pregunta anterior del usuario"
    },
    {
      "role": "assistant",
      "content": "Respuesta anterior del asistente"
    }
  ]
}
```

**Parámetros**:

| Campo | Tipo | Requerido | Descripción |
|-------|------|-----------|-------------|
| `message` | string | Sí | Pregunta o mensaje del usuario |
| `conversation_history` | array | No | Historial de conversación (últimas 4 interacciones) |

**Estructura de `conversation_history`**:
```json
[
  {
    "role": "user" | "assistant",
    "content": "Texto del mensaje"
  }
]
```

**Response**:
```json
{
  "response": "Según las políticas de TechCorp, las vacaciones se gestionan de la siguiente manera...",
  "suggestions": [
    "¿Cómo se solicitan las vacaciones?",
    "¿Cuántos días de vacaciones tengo disponibles?",
    "¿Puedo acumular vacaciones de un año a otro?"
  ]
}
```

**Campos de Response**:

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `response` | string | Respuesta del asistente en formato Markdown |
| `suggestions` | array[string] | 2-3 sugerencias de preguntas de seguimiento |

**Status Codes**:
- `200`: Éxito
- `400`: Mensaje vacío o inválido
- `500`: Error interno del servidor

**Ejemplo con cURL**:
```bash
curl -X POST "http://localhost:8000/api/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "¿Cuáles son los valores de la empresa?",
    "conversation_history": []
  }'
```

**Ejemplo con JavaScript (Fetch)**:
```javascript
const response = await fetch('http://localhost:8000/api/chat', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    message: '¿Cuáles son los valores de la empresa?',
    conversation_history: []
  })
})

const data = await response.json()
console.log(data.response)
console.log(data.suggestions)
```

**Ejemplo con Python (requests)**:
```python
import requests

url = "http://localhost:8000/api/chat"
payload = {
    "message": "¿Cuáles son los valores de la empresa?",
    "conversation_history": []
}

response = requests.post(url, json=payload)
data = response.json()

print(data["response"])
print(data["suggestions"])
```

---

## Modelos de Datos

### ChatRequest

Modelo Pydantic para el request del endpoint `/api/chat`.

```python
class ChatRequest(BaseModel):
    message: str
    conversation_history: list = []
```

**Campos**:
- `message` (str, requerido): Mensaje del usuario
- `conversation_history` (list, opcional): Historial de conversación

### ChatResponse

Modelo Pydantic para la respuesta del endpoint `/api/chat`.

```python
class ChatResponse(BaseModel):
    response: str
    suggestions: list = []
```

**Campos**:
- `response` (str): Respuesta del asistente
- `suggestions` (list[str]): Sugerencias contextuales

### Message (en conversation_history)

```python
{
    "role": "user" | "assistant",
    "content": "Texto del mensaje"
}
```

**Campos**:
- `role` (str): Rol del mensaje (`"user"` o `"assistant"`)
- `content` (str): Contenido del mensaje

---

## Códigos de Estado HTTP

| Código | Descripción |
|--------|-------------|
| `200` | Éxito - Request procesado correctamente |
| `400` | Bad Request - Mensaje vacío o formato inválido |
| `500` | Internal Server Error - Error en procesamiento RAG |

---

## Manejo de Errores

### Error 400 - Mensaje Vacío

**Request**:
```json
{
  "message": "",
  "conversation_history": []
}
```

**Response**:
```json
{
  "detail": "El mensaje no puede estar vacío"
}
```

### Error 500 - Error Interno

**Response**:
```json
{
  "detail": "Error al procesar el mensaje: [descripción del error]"
}
```

**Causas Comunes**:
- API key de Gemini inválida o sin cuota
- Error en el pipeline RAG
- Error de conexión con ChromaDB
- Error en generación de embeddings

---

## Rate Limiting

**Actual**: No hay rate limiting implementado.

**Recomendación para Producción**: Implementar rate limiting para evitar abuso.

---

## CORS

El backend está configurado para aceptar peticiones desde:

- `http://localhost:5173`
- `http://localhost:5174`
- `http://localhost:3000`
- `http://127.0.0.1:5173`
- `http://127.0.0.1:5174`

**Configuración**:
- `allow_credentials`: `true`
- `allow_methods`: `["*"]`
- `allow_headers`: `["*"]`

---

## Documentación Interactiva

FastAPI genera automáticamente documentación interactiva:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI JSON**: `http://localhost:8000/openapi.json`

### Usar Swagger UI

1. Abre `http://localhost:8000/docs` en el navegador
2. Expande el endpoint `/api/chat`
3. Haz clic en "Try it out"
4. Completa el request body
5. Haz clic en "Execute"
6. Ve la respuesta en la sección "Responses"

---

## Ejemplos de Uso

### Ejemplo 1: Pregunta Simple

**Request**:
```json
{
  "message": "¿Cuáles son los valores de la empresa?"
}
```

**Response**:
```json
{
  "response": "Los valores fundamentales de TechCorp son:\n\n- **Innovación**\n- **Integridad**\n- **Colaboración**\n- **Excelencia**",
  "suggestions": [
    "¿Qué significa innovación para TechCorp?",
    "¿Cómo se aplican estos valores en el día a día?"
  ]
}
```

### Ejemplo 2: Con Historial de Conversación

**Request**:
```json
{
  "message": "¿Cuáles son los requisitos?",
  "conversation_history": [
    {
      "role": "user",
      "content": "¿Cuál es el proceso de selección?"
    },
    {
      "role": "assistant",
      "content": "El proceso de selección incluye..."
    }
  ]
}
```

**Response**:
```json
{
  "response": "Los requisitos generales para el proceso de selección son...",
  "suggestions": [
    "¿Hay requisitos específicos por puesto?",
    "¿Cuál es el proceso de evaluación?"
  ]
}
```

**Nota**: El sistema usa el historial para entender el contexto de "requisitos" refiriéndose al proceso de selección.

### Ejemplo 3: Pregunta de Lista

**Request**:
```json
{
  "message": "Solo lista los valores, sin detalle"
}
```

**Response**:
```json
{
  "response": "- Innovación\n- Integridad\n- Colaboración\n- Excelencia",
  "suggestions": [
    "¿Puedes detallar cada valor?",
    "¿Cómo se definen estos valores?"
  ]
}
```

---

## Notas Técnicas

### Tiempo de Respuesta

- **Típico**: 2-5 segundos
- **Depende de**:
  - Velocidad de API de Gemini
  - Número de chunks recuperados
  - Complejidad de la pregunta
  - Longitud de la respuesta

### Formato de Respuesta

- Las respuestas están en formato **Markdown**
- Incluyen headers, listas, negritas, etc.
- El frontend renderiza el Markdown automáticamente

### Sugerencias Contextuales

- Generadas automáticamente por el LLM
- Basadas en la respuesta y pregunta original
- Pueden fallar silenciosamente (usa fallback)
- Siempre retornan 2-3 sugerencias cuando es posible

### Historial de Conversación

- Se recomienda enviar últimas 4 interacciones
- Mejora comprensión de preguntas de seguimiento
- No es requerido pero mejora calidad de respuestas

---

## Seguridad

### Variables de Entorno

- La API key de Gemini se carga desde `.env`
- Nunca se expone en la API
- No se incluye en respuestas

### Validación

- Todos los requests se validan con Pydantic
- Mensajes vacíos son rechazados
- Tipos de datos son validados automáticamente

### CORS

- Configurado solo para desarrollo local
- En producción, configurar origins específicos
- No permite todas las origins en producción

---

## Versión de API

**Versión Actual**: `1.0.0`

**Nota**: No hay versionado de API implementado actualmente. Para cambios breaking, considerar implementar versionado (ej: `/api/v1/chat`).
