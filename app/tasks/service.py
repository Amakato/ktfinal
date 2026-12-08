from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.tasks.models import Task
from app.tasks.schemas import TaskCreate, TaskUpdate
from app.projects.models import Project

def create_task(db: Session, task_in: TaskCreate, owner_id: int) -> Task:
    project = db.query(Project).filter(Project.id == task_in.project_id, Project.owner_id == owner_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Проект не найден или нет доступа")
    task = Task(**task_in.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def get_project_tasks(db: Session, project_id: int, owner_id: int) -> list[Task]:
    project = db.query(Project).filter(Project.id == project_id, Project.owner_id == owner_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Проект не найден")
    return db.query(Task).filter(Task.project_id == project_id).all()

def update_task(db: Session, task_id: int, task_in: TaskUpdate, owner_id: int) -> Task:
    task = (
        db.query(Task)
        .join(Project)
        .filter(Task.id == task_id, Project.owner_id == owner_id)
        .first()
    )
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Задача не найдена")
    for field, value in task_in.model_dump(exclude_unset=True).items():
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task
