from typing import List, Set, Union
from collections.abc import Iterable

from src.contracts.task import Task
from src.error.queue_errors import TaskDuplicateInQueueError, TaskTypeAddQueueError, FilterQueueByUnknownStatusError, FilterQueueByUnknownPriorityError
from src.contracts.descriptors.status import Status
from src.contracts.descriptors.priority import Priority


class TaskQueue:
    """Пользовательская коллекция"""
    def __init__(self):
        self._tasks: List[Task] = []
        self._ids: Set[str] = set()

    def __iter__(self) -> Iterable[Task]:
        yield from self._tasks

    def __len__(self) -> int:
        return len(self._tasks)
    
    def __contains__(self, id: str) -> bool:
        return id in self._ids

    def add(self, task: Task) -> None:
        if not isinstance(task, Task):
            raise TaskTypeAddQueueError()
        if task.id in self._ids:
            raise TaskDuplicateInQueueError(task.id)
        
        self._tasks.append(task)
        self._ids.add(task.id)

    def filter_by_status(self, status: Union[Status, str]) -> Iterable[Task]:
        try:
            status = Status(status)
        except Exception:
            raise FilterQueueByUnknownStatusError(status)
        
        for task in self._tasks:
            if task.status == status:
                yield task
    
    def filter_pending_and_in_progress(self) -> Iterable[Task]:
        for task in self._tasks:
            if task.status == Status.COMPLETED:
                yield task

    def filter_by_priority(self, priority: Union[Priority, str]) -> Iterable[Task]:
        try:
            priority = Priority(priority)
        except Exception:
            raise FilterQueueByUnknownPriorityError(priority)
        
        for task in self._tasks:
            if task.priority == priority:
                yield task

    @staticmethod
    def key_by_priority(task: Task) -> int:
        value_priority = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
        return value_priority.get(task.priority, -1)
    