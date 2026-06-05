import asyncio
from typing import Set

from src.contracts.task import Task
from src.error.queue_errors import TaskDuplicateInQueueError


class AsyncTaskQueue:
    """
    Использует asyncio.Queue и хранит множество ID для проверки уникальности
    """
    
    def __init__(self, maxsize: int = 0):
        """
        Инициализация асинхронной очереди
        """
        self._queue: asyncio.Queue[Task] = asyncio.Queue(maxsize=maxsize)
        self._ids: Set[str] = set()
    
    async def put(self, task: Task) -> None:
        """
        Асинхронно добавить задачу в очередь
        """
        if task.id in self._ids:
            raise TaskDuplicateInQueueError(task.id)
        
        await self._queue.put(task)
        self._ids.add(task.id)
    
    async def get(self) -> Task:
        """
        Асинхронно получить задачу из очереди
        """
        return await self._queue.get()
    
    def task_done(self) -> None:
        """Отметить текущую задачу как выполненную"""
        self._queue.task_done()
    
    async def join(self) -> None:
        """Дождаться выполнения всех задач в очереди"""
        await self._queue.join()
    
    def __len__(self) -> int:
        """Вернуть текущий размер очереди"""
        return self._queue.qsize()
    
    @property
    def is_empty(self) -> bool:
        """Проверить, пуста ли очередь """
        return self._queue.empty()
    
    def __contains__(self, task_id: str) -> bool:
        """
        Проверить, есть ли задача с указанным ID в очереди 
        """
        return task_id in self._ids