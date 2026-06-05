from typing import AsyncIterable
from pathlib import Path
import json
import asyncio

from src.contracts.task import Task
from src.logging import logging_result


class AsyncJsonlSource:
    """
    Асинхронный источник задач из JSONL файла
    """
    
    def __init__(self, path: Path, name: str = None):
        """
        Инициализация источника из JSONL
        """
        self.path = path
        self.name = name or f"jsonl:{path.name}"
    
    async def get_tasks(self) -> AsyncIterable[Task]:
        """
        Асинхронно читать задачи из JSONL файла
        """
        def read_file_sync():
            """Синхронное чтение файла"""
            tasks_data = []
            
            with self.path.open("r", encoding="utf-8") as file:
                for line_number, line in enumerate(file, 1):
                    line = line.strip()
                    if not line:
                        continue
                    
                    try:
                        data = json.loads(line)
                        tasks_data.append((line_number, data))
                    except json.JSONDecodeError as e:
                        logging_result(
                            False, 
                            name_source=self.name, 
                            error_line=line_number, 
                            error_text=f"Ошибка JSON: {e}"
                        )
            
            return tasks_data
        
        loop = asyncio.get_event_loop()
        tasks_data = await loop.run_in_executor(None, read_file_sync)
        
        for line_number, data in tasks_data:
            try:
                task = Task(
                    id=data.get("id"),
                    text=data.get("text"),
                    priority=data.get("priority"),
                    status=data.get("status")
                )
                logging_result(True, id=task.id, name_source=self.name)
                yield task
            except Exception as e:
                logging_result(False, name_source=self.name, error_line=line_number, error_text=str(e))