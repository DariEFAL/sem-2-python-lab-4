from typing import Optional, List
from pathlib import Path

class SourceError(Exception):
    pass


class InvalidFieldError(SourceError):
    """Неизвестное поле в источнике подачи заданий stdin"""
    def __init__(self, field: str, line: int, allowed_fields: Optional[List[str]] = None):
        self.field = field
        self.line = line
        self.allowed_fields = allowed_fields or ["text", "priority", "status"]
        super().__init__(f"Неизвестное поле: '{field}' в {line}. Допустимые поля: {", ".join(allowed_fields)}")


class InvalidSourceError(SourceError):
    """Недопустимый тип источника"""
    def __init__(self, source: str):
        self.source = source
        super().__init__(f"Недопустимый тип источника: '{source}' в . Допустимый тип TaskSource.")


class InvalidFieldInJsonlError(SourceError):
    """Недопустимое поле в jsonl файле"""
    def __init__(self, line_number: int, path: Path, field: str):
        self.line_number = line_number
        self.path = path
        self.field = field
        super().__init__(f"В строке {line_number} в {path} используется недопустимое поле: {field}")