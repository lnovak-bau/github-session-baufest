# Backend FastAPI con JWT

Aplicacion Web API en Python usando FastAPI que implementa un caso de uso de autenticacion JWT.

## Caracteristicas

- Login con credenciales fijas: `admin` / `admin123`.
- Emision de `access_token` con expiracion de **300 segundos**.
- Emision de `refresh_token` para renovar el token de acceso.
- Endpoint de refresh para obtener nuevos tokens.
- Gestion de dependencias con Poetry.
- Dockerfile y docker-compose para despliegue local con Docker.

## Estructura

```text
backend/
  app/
    main.py
  .dockerignore
  Dockerfile
  docker-compose.yml
  pyproject.toml
  README.md
```

## Requisitos

- Python 3.11+
- Poetry 1.8+
- Docker y Docker Compose (opcional, para ejecucion en contenedor)

## Instalacion y ejecucion local (Poetry)

1. Entrar a la carpeta del backend:

   ```bash
   cd backend
   ```

2. Instalar dependencias:

   ```bash
   poetry install
   ```

3. Ejecutar la API:

   ```bash
   poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

4. Abrir documentacion interactiva:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Ejecucion con Docker

Desde la carpeta `backend`:

```bash
docker compose up --build
```

La API quedara disponible en:

- http://localhost:8000

## Endpoints

### 1) Health check

- **GET** `/health`

Respuesta ejemplo:

```json
{
  "status": "ok"
}
```

### 2) Obtener token

- **POST** `/auth/token`

Body:

```json
{
  "username": "admin",
  "password": "admin123"
}
```

Respuesta ejemplo:

```json
{
  "access_token": "<jwt_access_token>",
  "token_type": "bearer",
  "expires_in": 300,
  "refresh_token": "<jwt_refresh_token>"
}
```

### 3) Refrescar token

- **POST** `/auth/refresh`

Body:

```json
{
  "refresh_token": "<jwt_refresh_token>"
}
```

Respuesta ejemplo:

```json
{
  "access_token": "<nuevo_jwt_access_token>",
  "token_type": "bearer",
  "expires_in": 300,
  "refresh_token": "<nuevo_jwt_refresh_token>"
}
```

## Variables de entorno

- `JWT_SECRET_KEY`: clave secreta para firmar/verificar JWT.

Ejemplo (PowerShell):

```powershell
$env:JWT_SECRET_KEY = "mi-clave-segura"
poetry run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

## Notas

- Este proyecto usa credenciales hardcodeadas para demostrar el flujo JWT.
- Para produccion, se recomienda usar un almacen de usuarios real, secretos robustos, HTTPS y rotacion segura de claves/tokens.