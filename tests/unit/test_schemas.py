import pytest
from pydantic import ValidationError

from app.schemas import TaskCreate, TaskUpdate


def test_valid_task():
    task = TaskCreate(title="Deploy ECS")

    assert task.title == "Deploy ECS"
    assert task.status == "pending"
    assert task.priority == "medium"


def test_empty_title():
    with pytest.raises(ValidationError):
        TaskCreate(title="")


def test_invalid_status():
    with pytest.raises(ValidationError):
        TaskCreate(title="Deploy ECS", status="invalid")


def test_invalid_priority():
    with pytest.raises(ValidationError):
        TaskCreate(title="Deploy ECS", priority="invalid")


def test_null_title_update():
    with pytest.raises(ValidationError):
        TaskUpdate(title=None)
