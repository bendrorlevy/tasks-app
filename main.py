import flet as ft
from dataclasses import dataclass


@dataclass
class Task:
    title: str
    priority: int = 1
    done: bool = False
    difficulty: str = "Medium"

    def describe(self) -> str:
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title} (priority {self.priority}, {self.difficulty})"

    def complete(self):
        self.done = True


def main(page: ft.Page):
    page.title = "Task List"

    tasks = [
        Task(title="Buy groceries", priority=2, difficulty="Easy"),
        Task(title="Clean the house", priority=1),
        Task(title="Finish project", priority=3, difficulty="Hard"),
    ]

    tasks[0].complete()

    for task in tasks:
        page.add(ft.Text(task.describe(), size=18))


ft.run(main)