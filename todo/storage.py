import json
from pathlib import Path

from .models import Task


def load(path: Path) -> list[Task]:
    if not path.exists():
        return []
    return [Task(**item) for item in json.loads(path.read_text())]


def save(path: Path, tasks: list[Task]) -> None:
    path.write_text(json.dumps([t.__dict__ for t in tasks], default=str, indent=2))
