from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.db.session import get_db
from src.db.models import Project, User
from src.api.deps import get_current_user

router = APIRouter()

@router.get("/")
def list_projects(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return db.query(Project).filter(Project.owner_id == current_user.id).all()

@router.post("/")
def create_project(name: str, description: str = "", db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    proj = Project(name=name, description=description, owner_id=current_user.id)
    db.add(proj)
    db.commit()
    db.refresh(proj)
    return proj
