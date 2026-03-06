from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import models, schemas
from app.database import get_db

router = APIRouter(
    prefix="/habits",
    tags=["logs"]
)


@router.post("/{habit_id}/logs", response_model=schemas.HabitLogResponse, status_code=201)
def log_completion(habit_id: int, log_data: schemas.HabitLogCreate, db: Session = Depends(get_db)):
    habit = db.query(models.Habit).filter(models.Habit.id == habit_id).first()
    if habit is None:
        raise HTTPException(status_code=404, detail="Habito no encontrado")

    new_log = models.HabitLog(
        habit_id=habit_id,
        note=log_data.note
    )
    db.add(new_log)
    db.commit()
    db.refresh(new_log)
    return new_log


@router.get("/{habit_id}/logs", response_model=List[schemas.HabitLogResponse])
def get_logs(habit_id: int, db: Session = Depends(get_db)):
    habit = db.query(models.Habit).filter(models.Habit.id == habit_id).first()
    if habit is None:
        raise HTTPException(status_code=404, detail="Habito no encontrado")

    logs = db.query(models.HabitLog).filter(models.HabitLog.habit_id == habit_id).all()
    return logs


@router.delete("/{habit_id}/logs/{log_id}", status_code=204)
def delete_log(habit_id: int, log_id: int, db: Session = Depends(get_db)):
    log = db.query(models.HabitLog).filter(
        models.HabitLog.id == log_id,
        models.HabitLog.habit_id == habit_id
    ).first()
    if log is None:
        raise HTTPException(status_code=404, detail="Registro no encontrado")
    db.delete(log)
    db.commit()