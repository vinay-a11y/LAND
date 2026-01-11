"""Project endpoints."""
from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from backend.api.deps import get_current_user
from backend.modules.auth.models import UserResponse
from backend.modules.project.models import ProjectCreate, ProjectUpdate, ProjectResponse
from backend.modules.project.service import ProjectService

router = APIRouter()

def get_service():
    from backend.modules.
project_service = ProjectService()

@router.post("/", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)
async def create_project(project_data: ProjectCreate, user: UserResponse = Depends(get_current_user)):
    """
    Create a new project.
    """
    return project_service.create_project(project_data, user.id)

@router.get("/", response_model=List[ProjectResponse])
async def list_projects(skip: int = 0, limit: int = 100, user: UserResponse = Depends(get_current_user)):
    """
    List all projects for the current user.
    """
    return project_service.list_projects(user.id, skip, limit)

@router.get("/{project_id}", response_model=ProjectResponse)
async def get_project(project_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Get specific project by ID.
    """
    project = project_service.get_project(project_id)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return project

@router.put("/{project_id}", response_model=ProjectResponse)
async def update_project(project_id: str, update_data: ProjectUpdate, user: UserResponse = Depends(get_current_user)):
    """
    Update project.
    """
    project = project_service.update_project(project_id, update_data)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return project

@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(project_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Delete project.
    """
    success = project_service.delete_project(project_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return None

@router.post("/{project_id}/agreements/{agreement_id}", response_model=ProjectResponse)
async def add_agreement_to_project(project_id: str, agreement_id: str, user: UserResponse = Depends(get_current_user)):
    """
    Add an agreement to a project.
    """
    project = project_service.add_agreement_to_project(project_id, agreement_id)
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Project not found")
    return project
