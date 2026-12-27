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

@ft.control
class TaskCard(ft.Container):
    task: Task | None = None

    def init(self):
        self.padding = 15
        self.border_radius = 10
        self.bgcolor = ft.Colors.GREEN_100 if self.task.done else ft.Colors.BLUE_100
        self.content = ft.Text(self.task.describe(), size=18, color=ft.Colors.BLACK)

def main(page: ft.Page):
    page.title = "Task List"

    tasks = [
        Task(title="Buy groceries", priority=2, difficulty="Easy"),
        Task(title="Clean the house", priority=1),
        Task(title="Finish project", priority=3, difficulty="Hard"),
    ]

    tasks[0].complete()

    for task in tasks:
        page.add(TaskCard(task=task))


ft.run(main)