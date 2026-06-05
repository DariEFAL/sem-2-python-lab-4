from typing import AsyncIterable
import asyncio

from src.contracts.task import Task
from src.logging import logging_result


class AsyncGenSource:
    """
    Создает указанное количество тестовых задач.
    """
    
    def __init__(self, count: int, name: str = "generator"):
        """
        Инициализация генератора задач.
        """
        self.count = count
        self.name = name
    
    async def get_tasks(self) -> AsyncIterable[Task]:
        """
        Асинхронно генерировать задачи.
        """
        priorities = ["высокий", "средний", "низкий"]
        
        for i in range(1, self.count + 1):
            priority = priorities[i % 3]
            
            try:
                task = Task(
                    text=f"Сгенерированная задача {i}",
                    priority=priority
                )
                logging_result(True, id=task.id, name_source=self.name)
                yield task
            except Exception as e:
                logging_result(False, name_source=self.name, error_line=i, error_text=str(e))
            
            await asyncio.sleep(0)

