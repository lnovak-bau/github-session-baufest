# AGENTS.md

Guia breve para agentes de IA que trabajen en este repositorio.

## Alcance del repositorio

- Proyecto principal: [backend](backend)
- Stack: Python 3.11, FastAPI, PyJWT, Uvicorn, Poetry
- Aplicacion demo JWT con login y refresh token

## Punto de entrada

- API: [backend/app/main.py](backend/app/main.py)
- Configuracion de dependencias: [backend/pyproject.toml](backend/pyproject.toml)
- Documentacion funcional y de uso: [backend/README.md](backend/README.md)

## Comandos de trabajo

Ejecutar siempre desde [backend](backend):

- Instalar dependencias: `poetry install`
- Levantar API local: `poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload`
- Levantar con Docker: `docker compose up --build`

## Convenciones del proyecto

- Mantener gestion de dependencias con Poetry (no agregar `requirements.txt` salvo pedido explicito).
- Preservar expiracion de access token en 300 segundos, salvo requerimiento contrario.
- Usar `JWT_SECRET_KEY` por variable de entorno para firma de tokens.
- Para cambios de API, actualizar tambien [backend/README.md](backend/README.md).

## Limites y consideraciones

- Es una demo: credenciales hardcodeadas y logica centralizada en un solo archivo.
- Si se endurece a produccion, priorizar modularizacion, tests y secretos robustos.
- No introducir cambios estructurales grandes sin solicitud explicita.

## Referencias

- Uso de endpoints y ejemplos de requests: [backend/README.md](backend/README.md)
- Imagen/ejecucion en contenedor: [backend/Dockerfile](backend/Dockerfile), [backend/docker-compose.yml](backend/docker-compose.yml)