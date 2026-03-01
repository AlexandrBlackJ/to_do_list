from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.task import TaskBase
from app.services.task_service import TaskService
from app.api.dependencies import get_current_active_user
from app.models.user import User

router = APIRouter(prefix="/projects/{project_id}/tasks", tags=["tasks"])

@router.get("/", response_model=List[TaskBase])
def get_tasks(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get all tasks for a project
    """
    return TaskService.get_project_tasks(db, project_id, current_user.id)

@router.get("/completed", response_model=List[TaskBase])
def get_completed_tasks(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get all completed tasks for a project
    """
    return TaskService.get_completed_tasks(db, project_id, current_user.id)

@router.get("/{task_id}", response_model=TaskBase)
def get_task(
    project_id: int,
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get a specific task
    """
    return TaskService.get_task(db, task_id, current_user.id)

@router.post("/", response_model=TaskBase, status_code=status.HTTP_201_CREATED)
def create_task(
    project_id: int,
    task: TaskBase,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Create a new task in a project
    """
    # Ensure project_id in path matches the one in body
    if task.project_id != project_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Project ID mismatch"
        )
    return TaskService.create_task(db, task, current_user.id)

@router.put("/{task_id}", response_model=TaskBase)
def update_task(
    project_id: int,
    task_id: int,
    task_update: TaskBase,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Update a task
    """
    return TaskService.update_task(db, task_id, task_update, current_user.id)

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    project_id: int,
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Delete a task
    """
    TaskService.delete_task(db, task_id, current_user.id)

@router.patch("/{task_id}/toggle", response_model=TaskBase)
def toggle_task_completion(
    project_id: int,
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Toggle task completion status
    """
    return TaskService.toggle_complete(db, task_id, current_user.id)