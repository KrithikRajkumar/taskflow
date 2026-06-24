from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models import Task
from app.models import Project


def create_project_safe(session: Session, name: str) -> Project:
    project = Project(name=name)
    session.add(project)
    try:
        session.commit()
        return project
    except IntegrityError:
        session.rollback()
        raise ValueError(f"A project named '{name}' already exists")

def create_task(session, title, project_id, priority="medium"):
    task = Task(title=title, project_id=project_id, priority=priority)
    session.add(task)
    session.commit()
    return task


def get_task(session, task_id):
    return session.get(Task, task_id)


def update_task(session, task_id, **changes):
    task = session.get(Task, task_id)
    if task is None:
        return None
    for field, value in changes.items():
        setattr(task, field, value)
    session.commit()
    return task


def delete_task(session, task_id):
    task = session.get(Task, task_id)
    if task is not None:
        session.delete(task)
        session.commit()

def list_open_tasks(session):
    stmt = (
        select(Task)
        .where(Task.done == False)
        .order_by(Task.priority.desc())
    )
    return session.scalars(stmt).all()

def move_task_to_project(session, task_id, new_project_id):
    try:
        task = session.get(Task, task_id)
        if task is None:
            raise ValueError("Task not found")
        task.project_id = new_project_id
        # imagine a second related change here that could fail
        session.commit()
        return task
    except Exception:
        session.rollback()       # undo everything on failure
        raise