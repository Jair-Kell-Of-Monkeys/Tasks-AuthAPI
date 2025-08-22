from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import or_
from .database import get_db
from .models import Task, User
from .schemas import TaskCreate, TaskUpdate, TaskOut
from .deps import get_current_user

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.post("", response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(
    task_in: TaskCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    task = Task(**task_in.model_dump(), owner_id=user.id)
    db.add(task); db.commit(); db.refresh(task)
    return task

@router.get("", response_model=List[TaskOut])
def list_tasks(
    skip: int = 0,
    limit: int = Query(50, le=100),
    completed: bool | None = None,
    search: str | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    q = db.query(Task).filter(Task.owner_id == user.id)
    if completed is not None:
        q = q.filter(Task.completed == completed)
    if search:
        like = f"%{search}%"
        q = q.filter(or_(Task.title.ilike(like), Task.description.ilike(like)))
    return q.order_by(Task.created_at.desc()).offset(skip).limit(limit).all()

@router.get("/{task_id}", response_model=TaskOut)
def get_task(task_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id, Task.owner_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task no encontrada")
    return task

@router.put("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: int, task_in: TaskUpdate, db: Session = Depends(get_db), user: User = Depends(get_current_user)
):
    task = db.query(Task).filter(Task.id == task_id, Task.owner_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task no encontrada")
    for k, v in task_in.model_dump(exclude_unset=True).items():
        setattr(task, k, v)
    db.commit(); db.refresh(task)
    return task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id, Task.owner_id == user.id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task no encontrada")
    db.delete(task); db.commit()
    return None
