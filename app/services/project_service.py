from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from typing import List, Optional

from app.models.project import Project
from app.models.user import User
from app.schemas.project import Tasks


class ProjectService:
    @staticmethod
    def get_user_projects(db: Session, user_id: int) -> List[Project]:
        return db.query(Project).filter(Project.owner_id == user_id).all()

    @staticmethod
    def get_project(db: Session, project_id: int, user_id: int) -> Optional[Project]:
        project = db.query(Project).filter(
            Project.id == project_id,
            Project.owner_id == user_id
        ).first()

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )

        return project

    @staticmethod
    def create_project(db: Session, project: Tasks, user_id: int) -> Project:
        db_project = Project(**project.model_dump(), owner_id=user_id)
        db.add(db_project)
        db.commit()
        db.refresh(db_project)
        return db_project

    @staticmethod
    def update_project(db: Session, project_id: int, project_update: Tasks, user_id: int) -> Project:
        project = ProjectService.get_project(db, project_id, user_id)

        for field, value in project_update.model_dump(exclude_unset=True).items():
            setattr(project, field, value)

        db.commit()
        db.refresh(project)
        return project

    @staticmethod
    def delete_project(db: Session, project_id: int, user_id: int):
        project = ProjectService.get_project(db, project_id, user_id)
        db.delete(project)
        db.commit()