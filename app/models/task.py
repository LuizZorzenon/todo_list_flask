from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Task:
    title: str
    description: str = ""
    status: str = "pending"
    priority = str = "medium"
    created_at = str = field(default_factory=lambda: datetime.now)

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "priority": self.priority,
            "created_at": self.created_at,
        }
