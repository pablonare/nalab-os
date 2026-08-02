# NALAB OS Backend Base

Base del backend para NALAB OS usando FastAPI y arquitectura modular, preparada para crecer sin reestructurar.

## Estructura

```text
backend/
├── app/
│   ├── api/        # Endpoints y enrutado HTTP
│   ├── core/       # Configuración, logging e inicialización transversal
│   ├── database/   # Base declarativa y sesión SQLAlchemy
│   ├── models/     # Modelos ORM (pendientes para próximos sprints)
│   ├── schemas/    # Esquemas Pydantic de entrada/salida
│   ├── services/   # Lógica de negocio desacoplada de la capa HTTP
│   ├── utils/      # Utilidades reutilizables
│   └── main.py     # Punto de entrada de la aplicación FastAPI
├── tests/          # Tests del backend
├── requirements.txt
├── .env.example
└── README.md
```

## Arranque local

1. Crear entorno virtual con Python 3.13.
2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

3. Copiar variables de entorno:

```bash
cp .env.example .env
```

4. Ejecutar API:

```bash
uvicorn app.main:app --reload
```

5. Abrir documentación:

- http://localhost:8000/docs

## Notas del sprint

- Este sprint implementa únicamente la base funcional de la API.
- No se incluye lógica de scraping todavía.
