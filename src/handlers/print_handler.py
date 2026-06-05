from typing import Any
from contextlib import asynccontextmanager
from typing import AsyncIterator

from src.contracts.task import Task
from src.contracts.task_handler import TaskHandler


class PrintHandler(TaskHandler):
    """
    Обработчик, выводящий информацию о задаче в консоль.
    """
    
    @property
    def name(self) -> str:
        return "print_handler"
    
    async def can_handle(self, task: Task) -> bool:
        """
        Может обработать любую задачу
        """
        return True
    
    async def handle(self, task: Task) -> Any:
        """
        Вывести задачу в консоль
        """
        print(f"\n[{self.name}] Обработка задачи {task.id}:")
        print(f"  Текст: {task.text}")
        print(f"  Приоритет: {task.priority}")
        print(f"  Статус: {task.status}")
        
        return {"status": "printed", "task_id": task.id}
    
    @asynccontextmanager
    async def context(self) -> AsyncIterator[None]:
        """
        Асинхронный контекстный менеджер для управления ресурсами
        """
        yield