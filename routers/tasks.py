from fastapi import APIRouter, HTTPException, Query, Depends
from pydantic import BaseModel, Field
from typing import Annotated

from database import get_db
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import Task 


router = APIRouter(
    prefix="/tasks",
    tags=["Your tasks"],
)

class TaskCreate(BaseModel):
    title: str
    priority: int = Field(
        ge=1,
        le=5,
        description="Priority from 1 to 5."
    )
    is_completed: bool = False
    

class TaskResponse(BaseModel):
    id: int
    title: str
    priority: int
    is_completed: bool


@router.get("")
def get_all_tasks(
    search: Annotated[
        str | None, 
        Query(description="Search by title")
    ] = None, db: Session = Depends(get_db)
):
    
    filtered_tasks = []
    tasks = db.scalars(select(Task)).all()
    
    if search is not None:
        for task in tasks:
            if search.lower() in task.title.lower():
                filtered_tasks.append(task)
            
        return filtered_tasks
    return tasks
            
                
@router.get("/{task_id}")
def read_task(task_id: int, db: Session = Depends(get_db)):

    task = db.get(Task, task_id)
    
    
    if task is None:
        raise HTTPException(
                status_code=404,
                detail="This task does not exist!"
            )
    return task


@router.post("", status_code=201)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    new_task = Task(**task.model_dump())

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    return {
        "message": "Task created!",
        "task": {
            "id": new_task.id,
            "title": task.title,
            "priority": task.priority,
            "is_completed": task.is_completed
        }
    }


@router.put("/{task_id}")
def update_task(task_id: int, task_data: TaskCreate, db: Session = Depends(get_db)):

    task = db.get(Task, task_id)
    
    if task is None:
        raise HTTPException(status_code=404, detail =" This task does not exist!")
    task.title, task.priority, task.is_completed = task_data.title, task_data.priority, task_data.is_completed

    db.commit()

    return {
        "message": "Task updated!",
        "task": {
            "id": task_id,
            "title": task.title,
            "priority": task.priority,
            "is_completed": task.is_completed
        }
    }

    
@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):

    task = db.get(Task, task_id)
    
    if task is None:
        raise HTTPException(status_code=404, detail="This task does not exist! ")

    deleted_task = {
    "id": task.id,
    "title": task.title,
    "priority": task.priority,
    "is_completed": task.is_completed
    }
    
    db.delete(task)
    db.commit()

    return {"message": "Task removed!",
            "task": deleted_task
        }