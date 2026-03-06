- Habit Tracker API

API REST para seguimiento de habitos diarios.
Construida con Python, FastAPI, PostgreSQL y SQLAlchemy.

- Como correr el proyecto

1. Crear entorno virtual: python -m venv venv
2. Activar: venv\Scripts\activate
3. Instalar dependencias: pip install -r requirements.txt
4. Crear base de datos PostgreSQL: CREATE DATABASE habit_tracker_db;
5. Copiar .env.example a .env y completar con tus datos
6. Correr: uvicorn app.main:app --reload

- Documentacion interactiva

http://localhost:8000/docs

- Tecnologias

- Python 3.10+
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic