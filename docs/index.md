# Sistema RAG TechCorp

Bienvenido a la documentación técnica del **Sistema de Retrieval-Augmented Generation (RAG)** para el asistente de RR.HH. de TechCorp.

## 📋 Descripción General

Este sistema implementa un asistente inteligente capaz de responder preguntas sobre políticas de recursos humanos utilizando técnicas de RAG. El sistema combina un backend FastAPI con un frontend React moderno, utilizando Google Gemini como modelo de lenguaje y ChromaDB como almacén vectorial persistente.

## 🎯 Objetivo

Proporcionar un asistente conversacional que pueda responder preguntas específicas sobre políticas de RR.HH. de TechCorp basándose únicamente en el conocimiento almacenado en documentos Markdown, garantizando respuestas precisas y contextualizadas.

## 🏗️ Arquitectura General

El sistema está compuesto por:

- **Backend**: API REST construida con FastAPI que procesa consultas usando RAG
- **Frontend**: Interfaz web moderna con React y Vite
- **Pipeline RAG**: Sistema de recuperación y generación aumentada con LangChain
- **Vector Store**: ChromaDB para almacenamiento persistente de embeddings
- **LLM**: Google Gemini 2.0 Flash para generación de respuestas

## ✨ Características Principales

- ✅ **RAG Completo**: Recuperación semántica de documentos relevantes
- ✅ **Interfaz Moderna**: UI/UX con efectos de escritura y diseño neumórfico
- ✅ **Sugerencias Contextuales**: Preguntas de seguimiento generadas automáticamente
- ✅ **Memoria de Conversación**: Contexto mantenido entre interacciones
- ✅ **Markdown Rendering**: Respuestas formateadas con soporte completo de Markdown
- ✅ **Persistencia**: Base de datos vectorial que persiste entre reinicios

## 🚀 Inicio Rápido

```bash
# Backend
cd backend
pip install -r requirements.txt
python main.py

# Frontend
cd frontend
npm install
npm run dev
```

## 📚 Estructura de la Documentación

Esta documentación está organizada en las siguientes secciones:

- **[Arquitectura](arquitectura.md)**: Visión general del sistema y flujo de datos
- **[Tecnologías](tecnologias.md)**: Stack tecnológico completo utilizado
- **[Backend](backend.md)**: Detalles de implementación del servidor FastAPI
- **[Frontend](frontend.md)**: Componentes React y diseño de la interfaz
- **[Pipeline RAG](rag-pipeline.md)**: Proceso completo de RAG explicado en detalle
- **[Características](features.md)**: Funcionalidades implementadas
- **[Instalación](instalacion.md)**: Guía paso a paso de instalación
- **[Guía de Uso](uso.md)**: Cómo usar el sistema
- **[API Reference](api-reference.md)**: Documentación de endpoints

## 🔒 Seguridad

**IMPORTANTE**: Este sistema utiliza variables de entorno para almacenar credenciales sensibles. Nunca subas archivos `.env` o API keys al repositorio. El archivo `.gitignore` está configurado para excluir estos archivos.

## 📝 Licencia

TechCorp - 2024

## 🤝 Contribuciones

Este proyecto es parte del sistema interno de TechCorp. Para contribuciones, contacta al equipo de desarrollo.
