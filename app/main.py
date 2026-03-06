from fastapi import FastAPI
from app.database import Base, engine
from app.routers import habits, logs

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Habit Tracker API",
    description="API para registrar y hacer seguimiento de habitos diarios.",
    version="0.1.0"
)

app.include_router(habits.router)
app.include_router(logs.router)


@app.get("/")
def root():
    return {"message": "Bienvenido. Entra a /docs para ver los endpoints disponibles."}
