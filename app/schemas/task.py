import enum

from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from enum import Enum

class PriorityEnum(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class TaskBase(BaseModel):
    id: int
    title: str
    description: str
    priority: enum.Enum
    start_time: datetime
    end_time:datetime
    status: bool
    project_id: int
    created_at: datetime
    updated_at: datetime
