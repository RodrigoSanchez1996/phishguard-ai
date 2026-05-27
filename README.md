# PhishGuard AI

Plataforma de detección de phishing en URLs orientada a producción. Esta etapa inicial define la arquitectura modular (FastAPI, ML, defensa por canonicalización y simulación de ataques léxicos) con respuestas mockeadas listas para evolucionar.

## Stack

- Python 3.11+
- FastAPI + Pydantic + Uvicorn
- PostgreSQL y Redis (preparados en Docker, sin lógica de negocio aún)
- pytest + httpx

## Estructura del proyecto

```
phish-guard/
├── app/
│   ├── api/          # Routers y dependencias HTTP
│   ├── core/         # Configuración y constantes
│   ├── schemas/      # Modelos Pydantic (request/response)
│   ├── services/     # Lógica de aplicación (mocks actuales)
│   ├── ml/           # Registro y modelos ML (futuro)
│   ├── security/     # Validación de URLs (extensible)
│   ├── db/           # SQLAlchemy y Redis (preparado)
│   └── main.py       # Punto de entrada FastAPI
├── tests/
├── docker-compose.yml
├── Dockerfile
└── pyproject.toml
```

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Información de bienvenida |
| GET | `/health` | Health check |
| POST | `/api/v1/predict` | Predicción mock de phishing |
| POST | `/api/v1/defense/canonicalize` | Canonicalización defensiva |
| POST | `/api/v1/attack/simulate` | Simulación de ataque léxico |

Documentación interactiva: [http://localhost:8000/docs](http://localhost:8000/docs)

### Ejemplo: predict

```bash
curl -X POST http://localhost:8000/api/v1/predict \
  -H "Content-Type: application/json" \
  -d '{"url": "https://example.com/login", "apply_defense": true}'
```

## Requisitos previos

- Python 3.11 o superior
- [Docker](https://docs.docker.com/get-docker/) y Docker Compose (opcional)

## Instalación local

```bash
cd phish-guard
python -m venv .venv

# Windows
.venv\Scripts\activate

# Linux / macOS
source .venv/bin/activate

pip install -e ".[dev]"
cp .env.example .env   # opcional: ajustar variables
```

## Ejecución local

```bash
uvicorn app.main:app --reload
```

La API quedará en `http://127.0.0.1:8000`.

## Tests

```bash
pytest
```

## Ejecución con Docker

```bash
cp .env.example .env   # opcional
docker compose up --build
```

Servicios:

- **api** — `http://localhost:8000`
- **postgres** — `localhost:5432`
- **redis** — `localhost:6379`

## Variables de entorno

Ver [.env.example](.env.example). Las credenciales por defecto son solo para desarrollo local.

## Próximos pasos

- Cargar modelos reales en `app/ml/`
- Persistencia y caché con PostgreSQL y Redis
- Pipelines de features y entrenamiento
- Autenticación y rate limiting en `app/security/`

## Licencia

Por definir.
