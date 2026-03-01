from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from typing import List, Optional

from app.models.task import Task
from app.models.project import Project
from app.schemas.task import TaskBase, PriorityEnum


class TaskService:
    @staticmethod
    def get_project_tasks(db: Session, project_id: int, user_id: int) -> List[Task]:
        # Verify project belongs to user
        project = db.query(Project).filter(
            Project.id == project_id,
            Project.owner_id == user_id
        ).first()

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )

        return db.query(Task).filter(Task.project_id == project_id).all()

    @staticmethod
    def get_completed_tasks(db: Session, project_id: int, user_id: int) -> List[Task]:
        # Verify project belongs to user
        project = db.query(Project).filter(
            Project.id == project_id,
            Project.owner_id == user_id
        ).first()

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )

        return db.query(Task).filter(
            Task.project_id == project_id,
            Task.is_completed == True
        ).all()

    @staticmethod
    def get_task(db: Session, task_id: int, user_id: int) -> Optional[Task]:
        task = db.query(Task).join(Project).filter(
            Task.id == task_id,
            Project.owner_id == user_id
        ).first()

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        return task

    @staticmethod
    def create_task(db: Session, task: TaskBase, user_id: int) -> Task:
        # Verify project belongs to user
        project = db.query(Project).filter(
            Project.id == task.project_id,
            Project.owner_id == user_id
        ).first()

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )

        db_task = Task(**task.model_dump())
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        return db_task

    @staticmethod
    def update_task(db: Session, task_id: int, task_update: TaskBase, user_id: int) -> Task:
        task = TaskService.get_task(db, task_id, user_id)

        for field, value in task_update.model_dump(exclude_unset=True).items():
            setattr(task, field, value)

        db.commit()
        db.refresh(task)
        return task

    @staticmethod
    def delete_task(db: Session, task_id: int, user_id: int):
        task = TaskService.get_task(db, task_id, user_id)
        db.delete(task)
        db.commit()

    @staticmethod
    def toggle_complete(db: Session, task_id: int, user_id: int) -> Task:
        task = TaskService.get_task(db, task_id, user_id)
        task.is_completed = not task.is_completed
        db.commit()
        db.refresh(task)
        return task