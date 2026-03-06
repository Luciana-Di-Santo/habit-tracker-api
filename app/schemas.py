from pydantic import BaseModel
from datetime import datetime
from typing import Optional


# Lo que el usuario manda para crear un habito
class HabitCreate(BaseModel):
    name: str
    description: Optional[str] = None
    frequency: Optional[str] = "daily"


# Para actualizar, todo es opcional porque quizas solo cambia el nombre
class HabitUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    frequency: Optional[str] = None
    is_active: Optional[bool] = None


# Lo que la API devuelve al consultar un habito
class HabitResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    frequency: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# Lo que el usuario manda para registrar que completo el habito
class HabitLogCreate(BaseModel):
    note: Optional[str] = None


# Lo que la API devuelve al consultar un registro
class HabitLogResponse(BaseModel):
    id: int
    habit_id: int
    completed_at: datetime
    note: Optional[str] = None

    class Config:
        from_attributes = True