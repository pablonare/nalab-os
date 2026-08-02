# NALAB OS Backend Base

Base backend para NALAB OS construida con FastAPI y preparada para crecer como SaaS modular.

## Stack

- Python 3.13
- FastAPI
- Uvicorn
- SQLAlchemy 2.0
- Pydantic v2
- SQLite
- python-dotenv

## Estructura y objetivo de cada carpeta

```text
backend/
├── app/
│   ├── api/
│   ├── core/
│   ├── database/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   └── main.py
├── tests/
├── requirements.txt
├── .env.example
└── README.md
```

- `app/api/`: define routers y endpoints HTTP; separa el contrato web del resto del sistema.
- `app/core/`: configuración global y concerns transversales (settings, logging, seguridad futura).
- `app/database/`: inicialización de engine, sesiones y base declarativa de SQLAlchemy.
- `app/models/`: modelos ORM que representarán entidades de negocio persistidas.
- `app/schemas/`: modelos Pydantic para validar y serializar requests/responses.
- `app/services/`: lógica de negocio desacoplada de la capa HTTP y de persistencia.
- `app/utils/`: utilidades compartidas y helpers sin acoplamiento fuerte.
- `app/main.py`: punto de entrada de FastAPI y composición final de la app.
- `tests/`: pruebas automatizadas para endpoints y módulos críticos.

## Principios aplicados

- Arquitectura modular orientada a dominio y por responsabilidad.
- Configuración por variables de entorno con defaults seguros para desarrollo.
- Logging centralizado para facilitar observabilidad.
- Separación estricta entre capa API, negocio y persistencia.
- Base preparada para escalar a Postgres, colas y microservicios sin reestructurar.

## Setup local

1. Entrar al backend:

```bash
cd backend
```

2. Crear entorno virtual (ejemplo con `venv`) e instalar dependencias:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. Crear archivo de entorno:

```bash
cp .env.example .env
```

4. Levantar el servidor:

```bash
uvicorn app.main:app --reload
```

5. Probar documentación:

- http://localhost:8000/docs

## Notas de este sprint

- Este sprint construye solo la base del backend.
- No se implementa lógica de scraping ni automatizaciones todavía.
- Incluye endpoints mínimos de `root` y `health` para validar operación.
