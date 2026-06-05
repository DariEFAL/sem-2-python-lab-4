import pytest

from src.handlers.print_handler import PrintHandler
from src.handlers.delay_handler import DelayHandler
from src.contracts.task import Task


@pytest.mark.asyncio
async def test_print_handler():
    """Тест обработчика печати."""
    handler = PrintHandler()
    task = Task(text="Test")
    
    assert handler.name == "print_handler"
    assert await handler.can_handle(task) is True
    
    result = await handler.handle(task)
    assert result["status"] == "printed"
    assert result["task_id"] == task.id


@pytest.mark.asyncio
async def test_delay_handler_can_handle():
    """Тест определения возможности обработки задачи."""
    handler = DelayHandler()
    
    high_priority_task = Task(text="High", priority="высокий")
    low_priority_task = Task(text="Low", priority="низкий")
    
    assert await handler.can_handle(high_priority_task) is True
    assert await handler.can_handle(low_priority_task) is False