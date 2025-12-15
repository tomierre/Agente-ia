# Guía de Instalación

## Requisitos Previos

### Backend

- **Python**: 3.10 o superior
- **pip**: Gestor de paquetes de Python
- **Conexión a Internet**: Para descargar dependencias y usar API de Gemini

### Frontend

- **Node.js**: 16 o superior
- **npm**: 8 o superior (incluido con Node.js)

### Verificar Instalación

```bash
# Verificar Python
python3 --version  # Debe ser 3.10+

# Verificar Node.js
node --version  # Debe ser 16+

# Verificar npm
npm --version  # Debe ser 8+
```

## Instalación Paso a Paso

### 1. Clonar el Repositorio

```bash
git clone https://github.com/tomierre/LLM-RRH.git
cd LLM-RRH
```

### 2. Configurar Backend

#### 2.1. Crear Entorno Virtual (Recomendado)

```bash
# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
# En macOS/Linux:
source venv/bin/activate

# En Windows:
venv\Scripts\activate
```

#### 2.2. Instalar Dependencias

```bash
cd backend
pip install -r requirements.txt
```

**Dependencias instaladas**:
- fastapi>=0.104.0
- uvicorn[standard]>=0.24.0
- langchain>=0.3.0
- langchain-google-genai>=2.0.0
- langchain-community>=0.3.0
- chromadb>=0.4.0
- python-dotenv>=1.0.0
- pydantic>=2.5.0

#### 2.3. Configurar Variables de Entorno

**Crear archivo `.env` en la raíz del proyecto**:

```bash
# Desde la raíz del proyecto
touch .env
```

**Editar `.env` y agregar**:

```env
GEMINI_API_KEY=tu_api_key_aqui
```

**Obtener API Key**:
1. Ir a [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Crear nueva API key
3. Copiar y pegar en `.env`

**⚠️ IMPORTANTE**: 
- El archivo `.env` está en `.gitignore`
- Nunca subas este archivo al repositorio
- No compartas tu API key

### 3. Configurar Frontend

#### 3.1. Instalar Dependencias

```bash
cd frontend
npm install
```

**Dependencias instaladas**:
- react ^18.2.0
- react-dom ^18.2.0
- react-markdown ^10.1.0
- vite ^5.0.8 (dev)

#### 3.2. Verificar Configuración

El frontend está configurado para conectarse a `http://localhost:8000` por defecto. Si necesitas cambiar esto, edita `src/Chat.jsx`:

```javascript
const API_URL = 'http://localhost:8000/api/chat'
```

### 4. Preparar Documentos de Conocimiento

#### 4.1. Verificar Directorio

El directorio `/knowledge` debe existir y contener archivos Markdown:

```bash
# Verificar estructura
ls knowledge/
# Debe mostrar: politicas_rrhh.md (o tus archivos)
```

#### 4.2. Agregar Documentos

Coloca archivos `.md` en el directorio `/knowledge`. El sistema cargará automáticamente todos los archivos Markdown al iniciar.

**Formato recomendado**:
- Usar headers (`##`, `###`) para estructura
- Mantener contenido organizado por secciones
- Usar Markdown estándar

## Ejecución

### Iniciar Backend

```bash
# Desde el directorio backend
cd backend
python main.py
```

**O con uvicorn directamente**:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Salida esperada**:
```
Inicializando pipeline RAG...
Encontrados 1 archivo(s) .md
  ✓ Cargado: politicas_rrhh.md
Documentos fragmentados en 45 chunks
Pipeline RAG inicializado correctamente
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Verificar**:
- Abrir `http://localhost:8000` en navegador
- Debe mostrar: `{"message": "TechCorp RAG API está funcionando"}`
- Abrir `http://localhost:8000/docs` para Swagger UI

### Iniciar Frontend

**En otra terminal**:

```bash
# Desde el directorio frontend
cd frontend
npm run dev
```

**Salida esperada**:
```
  VITE v5.0.8  ready in 500 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

**Verificar**:
- Abrir `http://localhost:5173` en navegador
- Debe mostrar la interfaz de chat

## Verificación de Instalación

### 1. Verificar Backend

```bash
# Test endpoint raíz
curl http://localhost:8000/

# Debe retornar:
# {"message":"TechCorp RAG API está funcionando"}
```

### 2. Verificar Frontend

- Abrir `http://localhost:5173`
- Debe mostrar interfaz de chat
- Debe mostrar preguntas sugeridas

### 3. Test Completo

1. Escribir pregunta en chat: "¿Cuáles son los valores de la empresa?"
2. Verificar que aparece respuesta
3. Verificar que aparecen sugerencias contextuales
4. Verificar efecto de escritura funciona

## Solución de Problemas

### Error: GEMINI_API_KEY no encontrada

**Problema**: Backend no encuentra la API key

**Solución**:
1. Verificar que `.env` existe en raíz del proyecto
2. Verificar que contiene `GEMINI_API_KEY=tu_key`
3. Verificar que no hay espacios alrededor del `=`
4. Reiniciar backend

### Error: ModuleNotFoundError

**Problema**: Faltan dependencias de Python

**Solución**:
```bash
cd backend
pip install -r requirements.txt
```

### Error: CORS

**Problema**: Frontend no puede conectar con backend

**Solución**:
1. Verificar que backend está corriendo en puerto 8000
2. Verificar que frontend está en puerto 5173 o 5174
3. Verificar configuración CORS en `main.py`

### Error: No se encuentran documentos

**Problema**: Backend no carga documentos

**Solución**:
1. Verificar que `/knowledge` existe
2. Verificar que contiene archivos `.md`
3. Verificar permisos de lectura
4. Revisar logs del backend

### Error: ChromaDB bloqueado

**Problema**: ChromaDB está siendo usado por otro proceso

**Solución**:
1. Cerrar otros procesos que usen ChromaDB
2. Eliminar `/chroma_db` y reiniciar (regenerará embeddings)

### Frontend no carga

**Problema**: Error al iniciar frontend

**Solución**:
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
npm run dev
```

## Instalación en Producción

### Backend

1. **Usar Gunicorn**:
```bash
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

2. **Configurar variables de entorno en servidor**:
```bash
export GEMINI_API_KEY=tu_key
```

3. **Usar reverse proxy (Nginx)**:
```nginx
server {
    listen 80;
    server_name tu-dominio.com;
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Frontend

1. **Build de producción**:
```bash
cd frontend
npm run build
```

2. **Servir con servidor estático**:
```bash
npm run preview
# O usar Nginx para servir /dist
```

## Actualización

### Actualizar Dependencias

**Backend**:
```bash
cd backend
pip install --upgrade -r requirements.txt
```

**Frontend**:
```bash
cd frontend
npm update
```

### Actualizar Código

```bash
git pull origin main
# Reiniciar backend y frontend
```

## Desinstalación

### Eliminar Entorno Virtual

```bash
deactivate  # Si está activo
rm -rf venv
```

### Eliminar Dependencias Frontend

```bash
cd frontend
rm -rf node_modules package-lock.json
```

### Eliminar Datos Generados

```bash
rm -rf chroma_db
```

**Nota**: Esto eliminará los embeddings. Se regenerarán al reiniciar.
