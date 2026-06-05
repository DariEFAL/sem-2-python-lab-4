import pytest
import asyncio

from src.queue.async_task_queue import AsyncTaskQueue
from src.contracts.task import Task
from src.error.queue_errors import TaskDuplicateInQueueError
from src.error.task_errors import IdDuplicateError


@pytest.mark.asyncio
async def test_queue_put_and_get():
    """Тест добавления и получения задачи из очереди."""
    queue = AsyncTaskQueue()
    task = Task(text="Test task")
    
    await queue.put(task)
    assert len(queue) == 1
    
    retrieved = await queue.get()
    assert retrieved.id == task.id


@pytest.mark.asyncio
async def test_queue_duplicate_id():
    """Тест запрета дублирования задач с одинаковым ID."""
    queue = AsyncTaskQueue()
    task = Task(text="Test", id="same_id")
    
    await queue.put(task)
    
    with pytest.raises(IdDuplicateError):
        await queue.put(Task(text="Another", id="same_id"))


@pytest.mark.asyncio
async def test_queue_contains():
    """Тест проверки наличия задачи в очереди."""
    queue = AsyncTaskQueue()
    task = Task(text="Test", id="task_123")
    
    await queue.put(task)
    
    assert "task_123" in queue
    assert "nonexistent" not in queue