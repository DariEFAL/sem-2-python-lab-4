from typing import Union
from datetime import datetime, timedelta

from src.contracts.descriptors.id import IdDescriptor
from src.contracts.descriptors.text import TextDescriptor
from src.contracts.descriptors.priority import Priority, PriorityDescriptor
from src.contracts.descriptors.status import Status, StatusDescriptor
from src.error.task_errors import TaskStatusError


class Task:
    id = IdDescriptor()
    text = TextDescriptor()
    priority = PriorityDescriptor()
    status = StatusDescriptor()

    __slots__ = ('_creation_time', '_completed_at')

    def __init__(self, *, 
                text: str, 
                id: Union[str, int, None] = None, 
                priority: Union[Priority, str, None] = None, 
                status: Union[Status, str, None] = None):
    
        self.id = id
        self.text = text
        self.priority = priority
        self.status = status
        object.__setattr__(self, '_creation_time', datetime.now())
        object.__setattr__(self, '_completed_at', None if self.status != Status.COMPLETED else datetime.now())
    
    def __str__(self) -> str:
        if self._completed_at:
            return (f"[{self.id}]\n"
                    f"Дата создания: {self.creation_time}\nДата выполнения: {self.completed_at}\n"
                    f"Статус: {self.status} | Приоритет: {self.priority}\n{self.text}\n")
        return (f"[{self.id}]\n"
                f"Дата создания: {self.creation_time}\n"
                f"Статус: {self.status} | Приоритет: {self.priority}\n{self.text}\n")

    @property
    def creation_time(self) -> datetime:
        """Время создания защищенный, только для чтения"""
        return self._creation_time
    
    @property
    def completed_at(self) -> datetime | None:
        """Время выполнения защищенный, только для чтения"""
        return self._completed_at

    @property
    def age(self) -> timedelta:
        """Сколько прошло времени с момента создания задачи"""
        return datetime.now() - self.creation_time
    
    def start(self) -> None:
        """Начать выполнение задачи"""
        if self.status != Status.PENDING:
            raise TaskStatusError(self.status)
        
        self.status = Status.IN_PROGRESS
    
    def complete(self) -> None:
        """Завершить задачу"""
        if self.status == Status.COMPLETED:
            raise TaskStatusError(self.status)
        
        self.status = Status.COMPLETED
        self._completed_at = datetime.now()

    

    



