from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from app.projects.models import Project
from app.projects.schemas import ProjectCreate

def create_project(db: Session, project_in: ProjectCreate, owner_id: int) -> Project:
    project = Project(**project_in.model_dump(), owner_id=owner_id)
    db.add(project)
    db.commit()
    db.refresh(project)
    return project

def get_user_projects(db: Session, owner_id: int) -> list[Project]:
    return db.query(Project).filter(Project.owner_id == owner_id).all()

def delete_project(db: Session, project_id: int, owner_id: int) -> None:
    project = db.query(Project).filter(Project.id == project_id, Project.owner_id == owner_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Проект не найден")
    db.delete(project)
    db.commit()
