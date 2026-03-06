from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import models, schemas
from app.database import get_db

router = APIRouter(
    prefix="/habits",
    tags=["habits"]
)


@router.post("/", response_model=schemas.HabitResponse, status_code=201)
def create_habit(habit: schemas.HabitCreate, db: Session = Depends(get_db)):
    new_habit = models.Habit(
        name=habit.name,
        description=habit.description,
        frequency=habit.frequency
    )
    db.add(new_habit)
    db.commit()
    db.refresh(new_habit)
    return new_habit


@router.get("/", response_model=List[schemas.HabitResponse])
def get_habits(db: Session = Depends(get_db)):
    habits = db.query(models.Habit).all()
    return habits


@router.get("/{habit_id}", response_model=schemas.HabitResponse)
def get_habit(habit_id: int, db: Session = Depends(get_db)):
    habit = db.query(models.Habit).filter(models.Habit.id == habit_id).first()
    if habit is None:
        raise HTTPException(status_code=404, detail="Habito no encontrado")
    return habit


@router.patch("/{habit_id}", response_model=schemas.HabitResponse)
def update_habit(habit_id: int, data: schemas.HabitUpdate, db: Session = Depends(get_db)):
    habit = db.query(models.Habit).filter(models.Habit.id == habit_id).first()
    if habit is None:
        raise HTTPException(status_code=404, detail="Habito no encontrado")

    if data.name is not None:
        habit.name = data.name
    if data.description is not None:
        habit.description = data.description
    if data.frequency is not None:
        habit.frequency = data.frequency
    if data.is_active is not None:
        habit.is_active = data.is_active

    db.commit()
    db.refresh(habit)
    return habit


@router.delete("/{habit_id}", status_code=204)
def delete_habit(habit_id: int, db: Session = Depends(get_db)):
    habit = db.query(models.Habit).filter(models.Habit.id == habit_id).first()
    if habit is None:
        raise HTTPException(status_code=404, detail="Habito no encontrado")
    db.delete(habit)
    db.commit()