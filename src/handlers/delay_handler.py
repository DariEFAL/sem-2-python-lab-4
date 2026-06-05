import asyncio
from typing import Any
from contextlib import asynccontextmanager
from typing import AsyncIterator

from src.contracts.task import Task
from src.contracts.task_handler import TaskHandler
from src.contracts.descriptors.priority import Priority


class DelayHandler(TaskHandler):
    """
    Обработчик с искусственной задержкой для эмуляции API запросов.
    Обрабатывает только задачи с высоким приоритетом
    """
    
    @property
    def name(self) -> str:
        return "delay_handler"
    
    async def can_handle(self, task: Task) -> bool:
        """
        Обрабатывает только задачи с высоким приоритетом
        """
        return task.priority == Priority.HIGH
    
    async def handle(self, task: Task) -> Any:
        """
        Эмулирует асинхронный API запрос с задержкой
        """
        print(f"  [{self.name}] Отправка запроса для задачи {task.id}...")
        
        await asyncio.sleep(2)
        
        print(f"  [{self.name}] Получен ответ для задачи {task.id}")
        
        return {"status": "api_processed", "task_id": task.id}
    
    @asynccontextmanager
    async def context(self) -> AsyncIterator[None]:
        """
        Эмулирует открытие и закрытие соединения с API.
        """
        print(f"  [{self.name}] Установка HTTP соединения...")
        try:
            yield
        finally:
            print(f"  [{self.name}] Закрытие HTTP соединения...")