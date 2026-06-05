import asyncio
from typing import List, Sequence, Optional
from contextlib import AsyncExitStack

from src.queue.async_task_queue import AsyncTaskQueue
from src.contracts.task import Task
from src.contracts.task_handler import TaskHandler
from src.error.queue_errors import NoHandlerFoundError
from src.logging import logging_result


class AsyncTaskExecutor:
    """
    Управляет очередью задач и распределяет их между обработчиками.
    """
    
    def __init__(self, handlers: Sequence[TaskHandler], workers_count: int = 3):
        self.queue = AsyncTaskQueue()
        self.handlers = handlers
        self.workers_count = workers_count
        self._workers: List[asyncio.Task] = []
        self._running = False
    
    async def add_task(self, task: Task) -> None:
        """
        Добавить задачу в очередь на выполнение
        """
        await self.queue.put(task)
    
    async def add_tasks(self, tasks: Sequence[Task]) -> None:
        """
        Добавить несколько задач в очередь
        """
        for task in tasks:
            await self.add_task(task)
    
    async def _find_handler(self, task: Task) -> Optional[TaskHandler]:
        """
        Найти подходящий обработчик для задачи
        """
        for handler in self.handlers:
            if await handler.can_handle(task):
                return handler
        return None
    
    async def _worker(self, worker_id: int) -> None:
        """
        Рабочий процесс, обрабатывающий задачи из очереди
        """
        async with AsyncExitStack() as exit_stack:
            for handler in self.handlers:
                if hasattr(handler, 'context') and callable(handler.context):
                    await exit_stack.enter_async_context(handler.context())
            
            while self._running:
                try:
                    task = await asyncio.wait_for(self.queue.get(), timeout=1.0)
                except asyncio.TimeoutError:
                    continue
                except asyncio.CancelledError:
                    break
                
                handler = await self._find_handler(task)
                
                if handler is None:
                    logging_result(False, id=task.id, error_text=str(NoHandlerFoundError(task.id)))
                    self.queue.task_done()
                    continue
                
                try:
                    result = await handler.handle(task)
                    logging_result(True, id=task.id, name_source=handler.name)
                except Exception as e:
                    logging_result(False, id=task.id, error_text=str(e))
                finally:
                    self.queue.task_done()
    
    async def start(self) -> None:
        """Запустить всех воркеров"""
        self._running = True
        self._workers = [
            asyncio.create_task(self._worker(i))
            for i in range(self.workers_count)
        ]
    
    async def stop(self) -> None:
        """Остановить всех воркеров"""
        self._running = False
        
        for worker in self._workers:
            worker.cancel()
        
        await asyncio.gather(*self._workers, return_exceptions=True)
        self._workers.clear()
    
    async def run(self) -> None:
        """Запустить обработку всех задач в очереди."""
        await self.start()
        await self.queue.join()
        await self.stop()