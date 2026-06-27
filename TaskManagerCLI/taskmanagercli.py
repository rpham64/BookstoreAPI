import functools
import shlex
from dataclasses import dataclass
from enum import Enum
from typing import Protocol, Generator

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

def require_tasks(func):
    """
    Wrapper function that wraps other functions
    Can be applied via @require_tasks on top of functions
    """
    @functools.wraps(func)
    def wrapper(self, *args, **kwargs):
        if len(self.tasks) == 0:
            print("No tasks yet.")
            return
        return func(self, *args, **kwargs)
    return wrapper

"""
Protocol in Python is similar to interface in Kotlin

The "..." is a placeholder for the output
"""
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

    @require_tasks
    def list_tasks(self, only_pending=False) -> list[Task]:
        if not only_pending:
            return self.tasks

        pending_tasks = [task for task in self.tasks if not task.done]
        return pending_tasks

    @require_tasks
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

def high_priority_tasks(manager: InMemoryTaskManager) -> Generator[Task, None, None]:
    for task in manager.tasks:
        if task.priority == Priority.HIGH and not task.done:
            yield task

def main():
    manager = InMemoryTaskManager()

    while True:
        command = input("> ").strip()
        if not command:
            continue

        parts = shlex.split(command)
        cmd = parts[0]

        if cmd == "add":
            title = parts[1]
            priority_str = parts[2] if len(parts) > 2 else "medium"
            priority = Priority(priority_str)
            manager.add(title, priority)
            task = manager.tasks[-1]
            print(f"Added: [{task.id}] {task.title} ({task.priority.value})")

        elif cmd == "complete":
            task_id = int(parts[1])
            task = next((t for t in manager.tasks if t.id == task_id), None)
            if task:
                manager.complete(task_id)
                print(f"Done: {task.title} ✅")

        elif cmd == "list":
            for task in manager.list_tasks():
                status = "✅" if task.done else "❌"
                print(f"[{task.id}] {status} {task.title} ({task.priority.value})")

        elif cmd == "pending":
            for task in manager.list_tasks(only_pending=True):
                print(f"[{task.id}] ❌ {task.title} ({task.priority.value})")

        elif cmd == "high":
            for task in high_priority_tasks(manager):
                print(f"[{task.id}] ❌ {task.title} (high)")

        elif cmd == "stats":
            total, done_count, pending_count = manager.stats()
            print(f"Total: {total} | Done: {done_count} | Pending: {pending_count}")

        elif cmd == "quit":
            print("Bye!")
            break

        else:
            print(f"Unknown command: {cmd}")