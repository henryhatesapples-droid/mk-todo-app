import sys
from pathlib import Path

from . import storage
from .models import Task
from .validation import InvalidTask, clean_title

DATA = Path("taken.json")


def main(argv: list[str]) -> int:
    tasks = storage.load(DATA)
    if argv[:1] == ["add"]:
        try:
            tasks.append(Task(title=clean_title(" ".join(argv[1:]))))
        except InvalidTask as error:
            print(error, file=sys.stderr)
            return 1
        storage.save(DATA, tasks)
    for number, task in enumerate(tasks, 1):
        print(f"{number}. [{'x' if task.done else ' '}] {task.title}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
