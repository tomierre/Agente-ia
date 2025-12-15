# Documentación del Sistema RAG TechCorp

Esta carpeta contiene la documentación técnica completa del sistema, generada con [MkDocs](https://www.mkdocs.org/) y el tema [Material](https://squidfunk.github.io/mkdocs-material/).

## Estructura

- `index.md`: Página principal de la documentación
- `arquitectura.md`: Arquitectura del sistema y flujo de datos
- `tecnologias.md`: Stack tecnológico completo
- `backend.md`: Detalles de implementación del backend FastAPI
- `frontend.md`: Componentes React y diseño de la interfaz
- `rag-pipeline.md`: Proceso completo de RAG explicado en detalle
- `features.md`: Funcionalidades implementadas
- `instalacion.md`: Guía paso a paso de instalación
- `uso.md`: Cómo usar el sistema
- `api-reference.md`: Documentación de endpoints de la API

## Instalación de MkDocs

```bash
pip install -r docs-requirements.txt
```

O instalar directamente:

```bash
pip install mkdocs mkdocs-material pymdown-extensions
```

## Servir la Documentación Localmente

```bash
mkdocs serve
```

La documentación estará disponible en: `http://127.0.0.1:8000`

## Generar Documentación Estática

```bash
mkdocs build
```

Esto generará la documentación estática en la carpeta `site/`.

## Desplegar a GitHub Pages

```bash
mkdocs gh-deploy
```

Esto desplegará la documentación a GitHub Pages usando la rama `gh-pages`.

## Configuración

La configuración de MkDocs está en `mkdocs.yml` en la raíz del proyecto.

## Notas Importantes

- **NO** incluir variables de entorno ni API keys en la documentación
- La documentación está diseñada para ser pública
- Todos los ejemplos usan placeholders para credenciales
