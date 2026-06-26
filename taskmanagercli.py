from dataclasses import dataclass
from enum import Enum
from typing import Protocol

"""
🧩 Task Manager CLI
Build a simple in-memory task manager that runs in a loop. No libraries needed beyond Python builtins.
Requirements

Task dataclass with fields: id (int), title (str), priority ("low" / "medium" / "high"), done (bool, default False)
TaskManager class with these methods:
    - add(title, priority="medium") — adds a task, auto-increments id
    - complete(task_id) — marks a task done
    - list_tasks(only_pending=False) — returns tasks; if only_pending=True, filters out done ones
    - stats() → returns a tuple: (total, done_count, pending_count)

A generator high_priority_tasks(manager) that yields only high-priority pending tasks
A decorator @require_tasks that prints "No tasks yet." and returns early if manager.tasks is empty — apply it to list_tasks and stats

A CLI loop using input():
    - Commands: add, complete, list, pending, high, stats, quit

Expected output (example session)
> add "Write tests" high
Added: [1] Write tests (high)

> add "Update docs" low
Added: [2] Update docs (low)

> list
[1] ❌ Write tests (high)
[2] ❌ Update docs (low)

> complete 1
Done: Write tests ✅

> stats
Total: 2 | Done: 1 | Pending: 1

> high
(nothing printed — no high-priority pending tasks left)

> quit
Bye!

Concepts this exercises
dataclass, @property, custom decorator, generator, *args/**kwargs or default args, list comprehension, 
tuple unpacking, f-strings, context manager is optional bonus.
"""

if __name__ == '__main__':
    # Print my main stuff here

class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

@dataclass
class Task:
    id: int
    title: str
    priority: Priority
    done: bool = False

class TaskManager(Protocol):
    def add(self, title, priority = Priority.MEDIUM) -> None: ...
    def complete(self, task_id) -> None: ...
    def list_tasks(self, only_pending: bool = False) -> list[Task]: ...
    def stats(self) -> tuple[int, int, int]: ...

class InMemoryTaskManager:  # No inheritance - Use structural subtyping
    def __init__(self):
        self.tasks: list[Task] = []
        self.next_id: int = 1

    def add(self, title, priority: Priority = Priority.MEDIUM) -> None:
        self.tasks.append(
            Task(
                id = self.next_id,
                title = title,
                priority = priority
            )
        )
        self.next_id += 1

    def complete(self, task_id) -> None:
        for task in self.tasks:
            if task.id == task_id:
                task.done = True
                return

    def list_tasks(self, only_pending=False) -> list[Task]:
        if not only_pending:
            return self.tasks

        pending_tasks = [task for task in self.tasks if not task.done]
        return pending_tasks

    def stats(self) -> tuple[int, int, int]:
        total = len(self.tasks)
        done_count = 0
        pending_count = 0

        for task in self.tasks:
            if task.done:
                done_count += 1
            else:
                pending_count += 1

        return total, done_count, pending_count