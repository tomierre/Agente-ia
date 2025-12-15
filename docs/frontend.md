# Frontend - React + Vite

## Estructura del Frontend

```
frontend/
├── src/
│   ├── main.jsx           # Entry point
│   ├── App.jsx            # Componente raíz
│   ├── App.css            # Estilos globales
│   ├── Chat.jsx           # Componente principal de chat
│   ├── Chat.css           # Estilos del chat
│   ├── AssistantMessage.jsx  # Componente de mensaje del asistente
│   ├── useTypingEffect.js    # Hook personalizado para efecto de escritura
│   └── index.css          # Estilos base
├── index.html             # HTML principal
├── package.json           # Dependencias y scripts
└── vite.config.js         # Configuración de Vite
```

## Componentes Principales

### 1. App.jsx - Componente Raíz

**Responsabilidades**:
- Renderiza el componente Chat
- Aplica estilos globales
- Configuración de la aplicación

### 2. Chat.jsx - Componente Principal

**Estado**:
- `messages`: Array de mensajes de la conversación
- `input`: Texto del input del usuario
- `loading`: Estado de carga

**Funcionalidades**:
- Envío de mensajes al backend
- Recepción y renderizado de respuestas
- Gestión de historial de conversación
- Manejo de sugerencias contextuales
- Scroll automático durante escritura

**Funciones principales**:

**handleSend()**:
- Valida input
- Prepara historial de conversación
- Envía POST a `/api/chat`
- Actualiza estado con respuesta
- Maneja errores

**handleSuggestionClick()**:
- Establece sugerencia en input
- Permite enviar sugerencia como pregunta

**scrollToBottom()**:
- Scroll suave al final del chat
- Se ejecuta cuando hay nuevos mensajes

### 3. AssistantMessage.jsx - Mensaje del Asistente

**Props**:
- `content`: Contenido del mensaje (Markdown)
- `isTyping`: Si está escribiendo actualmente
- `onTypingComplete`: Callback cuando termina de escribir

**Funcionalidades**:
- Efecto de escritura caracter por caracter
- Renderizado de Markdown con ReactMarkdown
- Cursor parpadeante durante escritura
- Transición suave al completar

### 4. useTypingEffect.js - Hook Personalizado

**Parámetros**:
- `text`: Texto completo a mostrar
- `speed`: Velocidad en ms por carácter (default: 30)
- `enabled`: Si el efecto está habilitado

**Retorna**:
- `displayedText`: Texto mostrado progresivamente
- `isTyping`: Si aún está escribiendo

**Características**:
- Pausas naturales en puntuación
- Pausas en saltos de línea
- Pausas antes de viñetas y headers
- Velocidad configurable

**Lógica de pausas**:
- `.`, `!`, `?`: 8x velocidad (pausa larga)
- `,`, `;`, `:`: 3x velocidad (pausa media)
- `\n`: 3x velocidad
- Antes de `-`: 4x velocidad
- Antes de `#`: 2x velocidad

## Estilos y Diseño

### Chat.css - Estilos del Chat

**Características de diseño**:

#### Chat Container
- Fondo: `#FAFAFA`
- Border radius: `20px`
- Box shadow: Neumorfismo suave
- Max width: `900px`
- Height: `80vh` (max `700px`)

#### Mensajes
- **Usuario**: Gradiente morado-azul, esquinas redondeadas
- **Asistente**: Fondo blanco-gris claro, panel de información
- Gap entre mensajes: `1rem`

#### Icono del Asistente
- Circular con gradiente morado
- Icono SVG de persona
- Sombra suave

#### Input
- Border radius: `25px`
- Focus: Borde morado con sombra
- Background: `#f8f9fa` → `white` en focus

#### Botón de Envío
- Circular (`50%` border-radius)
- Fondo: `#4A5568`
- Icono SVG `>` blanco
- Hover: Elevación y cambio de color

#### Sugerencias
- **Iniciales**: Chips con gradiente suave
- **Contextuales**: Chips más sutiles, aparecen después de respuestas
- Animación: Fade-in suave

### Efectos Visuales

#### Typing Cursor
```css
.typing-cursor {
  animation: blink 1s infinite;
}
```

#### Fade-in de Texto
```css
.typing-container :global(p),
.typing-container :global(li) {
  animation: fadeInText 0.15s ease-in;
}
```

#### Fade-in de Sugerencias
```css
.contextual-suggestions {
  animation: fadeInSuggestions 0.3s ease-in;
}
```

## Gestión de Estado

### Estado Local con useState

```javascript
const [messages, setMessages] = useState([])
const [input, setInput] = useState('')
const [loading, setLoading] = useState(false)
```

### Estructura de Mensajes

```javascript
{
  role: 'user' | 'assistant',
  content: string,
  isTyping?: boolean,
  suggestions?: string[]
}
```

### Actualización de Estado

**Agregar mensaje de usuario**:
```javascript
const newUserMessage = { role: 'user', content: userMessage }
setMessages(prev => [...prev, newUserMessage])
```

**Agregar mensaje del asistente**:
```javascript
const assistantMessage = { 
  role: 'assistant', 
  content: data.response,
  isTyping: true,
  suggestions: data.suggestions || []
}
setMessages(prev => [...prev, assistantMessage])
```

**Marcar como completado**:
```javascript
setMessages(prev => prev.map((m, i) => 
  i === idx ? { ...m, isTyping: false } : m
))
```

## Comunicación con Backend

### Configuración de API

```javascript
const API_URL = 'http://localhost:8000/api/chat'
```

### Request

```javascript
const response = await fetch(API_URL, {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({ 
    message: userMessage,
    conversation_history: recentHistory
  }),
})
```

### Response Handling

```javascript
const data = await response.json()
// data.response: string
// data.suggestions: string[]
```

## Características de UX

### 1. Efecto de Escritura

- Caracteres aparecen progresivamente
- Velocidad natural (30ms por carácter)
- Pausas en puntuación
- Cursor parpadeante

### 2. Scroll Automático

- Scroll suave al agregar mensajes
- Scroll continuo durante escritura (cada 100ms)
- Scroll al final cuando termina de escribir

### 3. Sugerencias Contextuales

- Aparecen después de cada respuesta
- Animación de fade-in
- Clickeables para enviar como pregunta
- Se ocultan cuando hay nueva pregunta

### 4. Estados de Carga

- Botón deshabilitado durante carga
- Spinner en botón de envío
- Mensaje de "escribiendo..." con dots animados

### 5. Manejo de Errores

- Mensaje de error amigable
- No bloquea la interfaz
- Permite reintentar

## Renderizado de Markdown

### ReactMarkdown

```javascript
<ReactMarkdown>{content}</ReactMarkdown>
```

**Soporta**:
- Headers (`#`, `##`, `###`)
- Listas (`-`, `*`, números)
- Negritas (`**texto**`)
- Código inline (`` `código` ``)
- Párrafos y saltos de línea

### Estilos de Markdown

Definidos en `Chat.css`:
- Headers con diferentes tamaños
- Listas con espaciado adecuado
- Negritas con peso de fuente
- Código con fondo gris

## Optimizaciones

### useRef para Referencias

```javascript
const messagesEndRef = useRef(null)
```

**Uso**: Referencia al final del chat para scroll

### useEffect para Efectos Secundarios

```javascript
useEffect(() => {
  scrollToBottom()
}, [messages])
```

**Uso**: Scroll cuando cambian los mensajes

### setInterval para Scroll Continuo

```javascript
useEffect(() => {
  const timer = setInterval(() => {
    if (lastMessage && lastMessage.isTyping) {
      scrollToBottom()
    }
  }, 100)
  return () => clearInterval(timer)
}, [messages])
```

**Uso**: Scroll continuo durante escritura

## Scripts Disponibles

### Desarrollo

```bash
npm run dev
```

Inicia servidor de desarrollo en `http://localhost:5173`

### Build

```bash
npm run build
```

Genera build optimizado en `/dist`

### Preview

```bash
npm run preview
```

Previsualiza build de producción

## Configuración de Vite

**vite.config.js**:
```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
})
```

## Dependencias

### Producción

- `react`: Framework UI
- `react-dom`: Renderizado React
- `react-markdown`: Renderizado Markdown

### Desarrollo

- `vite`: Build tool
- `@vitejs/plugin-react`: Plugin React para Vite
- `@types/react`: Tipos TypeScript (opcional)

## Responsive Design

### Media Queries

```css
@media (max-width: 768px) {
  .chat-container {
    height: 85vh;
    border-radius: 15px;
  }
  .message-content {
    max-width: 85%;
  }
}
```

**Adaptaciones móviles**:
- Altura ajustada
- Padding reducido
- Tamaños de fuente ajustados
