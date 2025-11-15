from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app import crud
from app.db.database import get_db
from app.schemas import (
    User,
    UserCreate,
    UserUpdate,
    Project,
    ProjectCreate,
    ProjectUpdate,
    Task,
    TaskCreate,
    TaskUpdate,
    Workspace,
    WorkspaceCreate,
    WorkspaceUpdate,
)

api_router = APIRouter()


# User Routes
@api_router.post("/users", response_model=User, status_code=201)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    """Create a new user"""
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_user(db=db, user=user)


@api_router.get("/users/{user_id}", response_model=User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    """Get user by ID"""
    db_user = crud.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


# Project Routes
@api_router.post("/projects", response_model=Project, status_code=201)
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    """Create a new project"""
    return crud.create_project(db=db, project=project)


@api_router.get("/projects", response_model=List[Project])
def read_projects(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    workspace_id: Optional[int] = Query(None),
    db: Session = Depends(get_db)
):
    """Get list of projects"""
    projects = crud.get_projects(db, skip=skip, limit=limit, workspace_id=workspace_id)
    return projects


@api_router.get("/projects/{project_id}", response_model=Project)
def read_project(project_id: int, db: Session = Depends(get_db)):
    """Get project by ID"""
    db_project = crud.get_project(db, project_id=project_id)
    if db_project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return db_project


@api_router.put("/projects/{project_id}", response_model=Project)
def update_project(
    project_id: int,
    project: ProjectUpdate,
    db: Session = Depends(get_db)
):
    """Update a project"""
    db_project = crud.update_project(db, project_id=project_id, project=project)
    if db_project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return db_project


@api_router.delete("/projects/{project_id}", status_code=204)
def delete_project(project_id: int, db: Session = Depends(get_db)):
    """Delete a project"""
    if not crud.delete_project(db, project_id=project_id):
        raise HTTPException(status_code=404, detail="Project not found")
    return None


# Task Routes
@api_router.post("/tasks", response_model=Task, status_code=201)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    """Create a new task"""
    # Verify project exists
    db_project = crud.get_project(db, project_id=task.project_id)
    if db_project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return crud.create_task(db=db, task=task)


@api_router.get("/tasks", response_model=List[Task])
def read_tasks(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    project_id: Optional[int] = Query(None),
    completed: Optional[bool] = Query(None),
    assignee_id: Optional[int] = Query(None),
    db: Session = Depends(get_db)
):
    """Get list of tasks"""
    tasks = crud.get_tasks(
        db,
        skip=skip,
        limit=limit,
        project_id=project_id,
        completed=completed,
        assignee_id=assignee_id
    )
    return tasks


@api_router.get("/tasks/{task_id}", response_model=Task)
def read_task(task_id: int, db: Session = Depends(get_db)):
    """Get task by ID"""
    db_task = crud.get_task(db, task_id=task_id)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task


@api_router.put("/tasks/{task_id}", response_model=Task)
def update_task(
    task_id: int,
    task: TaskUpdate,
    db: Session = Depends(get_db)
):
    """Update a task"""
    db_task = crud.update_task(db, task_id=task_id, task=task)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_task


@api_router.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Delete a task"""
    if not crud.delete_task(db, task_id=task_id):
        raise HTTPException(status_code=404, detail="Task not found")
    return None


# Workspace Routes
@api_router.post("/workspaces", response_model=Workspace, status_code=201)
def create_workspace(workspace: WorkspaceCreate, db: Session = Depends(get_db)):
    """Create a new workspace"""
    return crud.create_workspace(db=db, workspace=workspace)


@api_router.get("/workspaces", response_model=List[Workspace])
def read_workspaces(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get list of workspaces"""
    workspaces = crud.get_workspaces(db, skip=skip, limit=limit)
    return workspaces


@api_router.get("/workspaces/{workspace_id}", response_model=Workspace)
def read_workspace(workspace_id: int, db: Session = Depends(get_db)):
    """Get workspace by ID"""
    db_workspace = crud.get_workspace(db, workspace_id=workspace_id)
    if db_workspace is None:
        raise HTTPException(status_code=404, detail="Workspace not found")
    return db_workspace

