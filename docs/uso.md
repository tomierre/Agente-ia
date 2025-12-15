# Guía de Uso

## Inicio Rápido

### 1. Iniciar el Sistema

**Terminal 1 - Backend**:
```bash
cd backend
python main.py
```

**Terminal 2 - Frontend**:
```bash
cd frontend
npm run dev
```

### 2. Acceder a la Interfaz

Abrir navegador en: `http://localhost:5173`

## Interfaz de Usuario

### Pantalla Inicial

Al abrir la aplicación verás:

1. **Mensaje de Bienvenida**:
   - Saludo del asistente
   - Descripción de capacidades
   - Invitación a hacer preguntas

2. **Preguntas Sugeridas**:
   - Chips con preguntas comunes
   - Clickeables para enviar rápidamente
   - Ejemplos:
     - "Política de Vacaciones"
     - "Proceso de Contratación"
     - "Valores de la Empresa"

### Área de Chat

- **Mensajes del Usuario**: Aparecen a la derecha con fondo morado-azul
- **Mensajes del Asistente**: Aparecen a la izquierda con icono y fondo claro
- **Efecto de Escritura**: El asistente "escribe" la respuesta caracter por caracter
- **Scroll Automático**: El chat se desplaza automáticamente durante la conversación

## Cómo Hacer Preguntas

### Método 1: Escribir Manualmente

1. Escribe tu pregunta en el campo de texto inferior
2. Presiona Enter o haz clic en el botón de envío (flecha `>`)
3. Espera la respuesta del asistente

### Método 2: Usar Sugerencias

1. Haz clic en una de las preguntas sugeridas (chips superiores)
2. La pregunta se carga automáticamente en el campo de texto
3. Presiona Enter o haz clic en enviar

### Método 3: Sugerencias Contextuales

1. Después de recibir una respuesta, aparecen sugerencias contextuales
2. Haz clic en cualquier sugerencia para hacer esa pregunta
3. El sistema mantiene el contexto de la conversación

## Tipos de Preguntas

### Preguntas Generales

**Ejemplos**:
- "¿Cuáles son los valores de la empresa?"
- "Dame información sobre el proceso de selección"
- "Políticas de vacaciones"

**Respuesta**: Información completa sobre el tema

### Preguntas de Lista

**Ejemplos**:
- "Lista los valores de la empresa"
- "Nombra los pasos del proceso de selección"
- "Solo los valores, sin detalle"

**Respuesta**: Lista concisa sin descripciones adicionales

### Preguntas de Detalle

**Ejemplos**:
- "Detalla cada valor de la empresa"
- "Explica cómo funciona el proceso de selección"
- "¿Cómo se solicitan las vacaciones?"

**Respuesta**: Información detallada y completa

### Preguntas de Seguimiento

**Ejemplos**:
- Después de preguntar sobre valores: "¿Qué significa innovación?"
- Después de preguntar sobre proceso: "¿Cuáles son los requisitos?"

**Respuesta**: El sistema usa el contexto de la conversación para responder

## Características de la Interfaz

### Efecto de Escritura

- El asistente "escribe" la respuesta caracter por caracter
- Velocidad natural con pausas en puntuación
- Cursor parpadeante durante la escritura
- Transición suave al completar

### Formato de Respuestas

Las respuestas del asistente incluyen:

- **Headers**: Títulos y subtítulos (`##`, `###`)
- **Listas**: Con viñetas (`-`) o numeradas
- **Negritas**: Para términos importantes (`**texto**`)
- **Estructura**: Organizada y fácil de leer

### Sugerencias Contextuales

Después de cada respuesta:

- Aparecen 2-3 sugerencias de seguimiento
- Generadas automáticamente basadas en la respuesta
- Clickeables para continuar la conversación
- Animación de aparición suave

### Estados Visuales

- **Escribiendo**: Dots animados en mensaje del asistente
- **Cargando**: Botón de envío muestra spinner
- **Completado**: Sugerencias aparecen debajo de la respuesta

## Mejores Prácticas

### Para Obtener Mejores Resultados

1. **Sé Específico**: 
   - ✅ "¿Cuáles son los requisitos para vacaciones?"
   - ❌ "vacaciones"

2. **Usa el Contexto**:
   - Haz preguntas de seguimiento relacionadas
   - El sistema mantiene el contexto de la conversación

3. **Aprovecha las Sugerencias**:
   - Las sugerencias contextuales guían la conversación
   - Exploran aspectos relacionados

4. **Reformula si es Necesario**:
   - Si la respuesta no es la esperada, reformula la pregunta
   - Prueba diferentes formas de preguntar

### Ejemplos de Conversaciones

#### Conversación 1: Explorando Valores

```
Usuario: ¿Cuáles son los valores de la empresa?
Asistente: [Lista los valores con descripciones]

Usuario: [Clic en sugerencia] ¿Puedes detallar cada valor?
Asistente: [Detalla cada valor individualmente]

Usuario: [Clic en sugerencia] ¿Cómo se aplican estos valores?
Asistente: [Explica aplicación práctica]
```

#### Conversación 2: Proceso de Selección

```
Usuario: Proceso de Contratación
Asistente: [Explica proceso completo]

Usuario: [Clic en sugerencia] ¿Cuáles son los requisitos generales?
Asistente: [Lista requisitos]

Usuario: ¿Y los requisitos específicos?
Asistente: [Usa contexto para responder sobre requisitos específicos]
```

## Limitaciones

### Lo que el Sistema NO Puede Hacer

1. **Información Fuera del Contexto**:
   - Solo responde basándose en documentos en `/knowledge`
   - Si la información no está, dirá: "No tengo esa información..."

2. **Memoria Persistente**:
   - Las conversaciones no se guardan entre sesiones
   - Cada vez que recargas la página, empieza de nuevo

3. **Múltiples Idiomas**:
   - Actualmente optimizado para español
   - Puede funcionar en otros idiomas pero no está optimizado

4. **Archivos Adjuntos**:
   - No puede procesar imágenes o PDFs directamente
   - Solo procesa archivos Markdown en `/knowledge`

## Solución de Problemas

### La Respuesta es "No tengo esa información"

**Posibles Causas**:
1. La información no está en los documentos
2. La pregunta no coincide con términos en los documentos
3. Los documentos no se cargaron correctamente

**Soluciones**:
1. Reformula la pregunta con términos diferentes
2. Verifica que los documentos estén en `/knowledge`
3. Revisa los logs del backend para ver qué chunks se recuperaron

### El Efecto de Escritura No Funciona

**Posibles Causas**:
1. Error en el frontend
2. Respuesta muy corta

**Soluciones**:
1. Recarga la página
2. Verifica la consola del navegador para errores

### Las Sugerencias No Aparecen

**Posibles Causas**:
1. El backend no generó sugerencias
2. Error en la generación

**Soluciones**:
1. Verifica los logs del backend
2. Las sugerencias pueden fallar silenciosamente (se usa fallback)

### El Chat No Responde

**Posibles Causas**:
1. Backend no está corriendo
2. Error de conexión
3. CORS bloqueado

**Soluciones**:
1. Verifica que backend esté en `http://localhost:8000`
2. Verifica que frontend esté en `http://localhost:5173` o `5174`
3. Revisa la consola del navegador para errores

## Tips Avanzados

### Usar el Historial de Conversación

El sistema mantiene las últimas 4 interacciones en memoria. Puedes hacer referencias a preguntas anteriores:

```
Usuario: ¿Cuáles son los valores?
Asistente: [Respuesta]

Usuario: ¿Y el proceso de selección?
Asistente: [Respuesta, mantiene contexto de valores]

Usuario: ¿Cómo se relacionan?
Asistente: [Usa contexto de ambas preguntas]
```

### Explorar con Sugerencias

Las sugerencias contextuales son generadas por el LLM y pueden descubrirte aspectos que no habías considerado. Úsalas para explorar el conocimiento disponible.

### Combinar Tipos de Preguntas

Combina preguntas generales con específicas:

1. Empieza con pregunta general
2. Usa sugerencias para profundizar
3. Pide detalles específicos cuando sea necesario

## API de Documentación

Si quieres probar la API directamente:

1. Abre `http://localhost:8000/docs` en el navegador
2. Usa la interfaz Swagger para probar endpoints
3. Ver documentación completa de la API

## Feedback

Si encuentras problemas o tienes sugerencias:

1. Revisa los logs del backend para información de debug
2. Verifica la consola del navegador para errores del frontend
3. Documenta el problema con detalles para el equipo de desarrollo
