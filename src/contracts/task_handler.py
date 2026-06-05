from typing import Protocol, Any, runtime_checkable
from contextlib import AbstractAsyncContextManager

from src.contracts.task import Task


@runtime_checkable
class TaskHandler(Protocol):
    @property
    def name(self) -> str:
        """Имя обработчика  для логирования"""
        ...
    
    async def can_handle(self, task: Task) -> bool:
        """
        Проверить, может ли обработчик обработать задачу
        """
        ...
    
    async def handle(self, task: Task) -> Any:
        """
        Асинхронно обработать задачу
        """
        ...
    
    def context(self) -> AbstractAsyncContextManager:
        """
        Вернуть асинхронный контекстный менеджер для управления ресурсами
        """
        ...