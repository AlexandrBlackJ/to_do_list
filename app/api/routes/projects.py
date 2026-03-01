from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.project import Tasks
from app.services.project_service import ProjectService
from app.api.dependencies import get_current_active_user
from app.models.user import User

router = APIRouter(prefix="/projects", tags=["projects"])

@router.get("/", response_model=List[Tasks])
def get_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get all projects for current user
    """
    return ProjectService.get_user_projects(db, current_user.id)

@router.get("/{project_id}", response_model=Tasks)
def get_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Get a specific project by ID
    """
    return ProjectService.get_project(db, project_id, current_user.id)

@router.post("/", response_model=Tasks, status_code=status.HTTP_201_CREATED)
def create_project(
    project: Tasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Create a new project
    """
    return ProjectService.create_project(db, project, current_user.id)

@router.put("/{project_id}", response_model=Tasks)
def update_project(
    project_id: int,
    project_update: Tasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Update a project
    """
    return ProjectService.update_project(db, project_id, project_update, current_user.id)

@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """
    Delete a project
    """
    ProjectService.delete_project(db, project_id, current_user.id)