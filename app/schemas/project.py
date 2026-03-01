from pydantic import BaseModel
from datetime import datetime


class Tasks(BaseModel):
    id: int
    title: str
    description: str
    priority: str
    start_time: datetime
    end_time: datetime
    status: bool
    project_id: int
    created_at: datetime
    updated_at: datetime
