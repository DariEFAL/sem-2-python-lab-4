from typing import Any


class QueueError(Exception):
    """Базовое исключение для всех ошибок, связанных с очередью"""
    pass


class TaskDuplicateInQueueError(QueueError):
    """Исключение: такая задача уже добавлена в очередь"""
    def __init__(self, value: str):
        self.value = value
        super().__init__(f"Задача с ID '{value}' уже добавлена в очередь")


class TaskTypeAddQueueError(QueueError):
    """Исключение: неверный тип задачи при добавлении в очередь"""
    def __init__(self):
        super().__init__("В очередь можно добавлять только задачи типа Task")


class FilterQueueByUnknownStatusError(QueueError):
    """Исключение: фильтрация по неизвестному статусу"""
    def __init__(self, status: Any):
        self.status = status
        super().__init__(f"Фильтрация очереди по неизвестному статусу: {status}")


class FilterQueueByUnknownPriorityError(QueueError):
    """Исключение: фильтрация по неизвестному приоритету"""
    def __init__(self, priority: Any):
        self.priority = priority
        super().__init__(f"Фильтрация очереди по неизвестному приоритету: {priority}")


class NoHandlerFoundError(QueueError):
    """Исключение: для задачи не найден подходящий обработчик"""
    def __init__(self, task_id: str):
        self.task_id = task_id
        super().__init__(f"Для задачи '{task_id}' не найден подходящий обработчик")