from pathlib import Path
from typing import Any, List
import shlex

import typer
from typer.testing import CliRunner

from src.queue.task_queue import TaskQueue
from src.inbox.core import InboxApp
from src.sources.json import JsonSource
from src.sources.genirator import GenSource
from src.sources.stdin import StdinSource
from src.logging import logging_result


class CliTask:
    """Класс для управления CLI приложением"""
    def __init__(self):
        self.queue = TaskQueue()
        self.cli = typer.Typer()
        self.setup_commands()

    def setup_commands(self) -> None:
        """Настроить все команды"""

        @self.cli.command("read")
        def read(
            jsonl: List[Path] = typer.Option(
                default_factory=list,
                help="Read task from file jsonl",
                exists=True,
                dir_okay=False,
                readable=True,
            ),
            gen: List[int] = typer.Option(
                default_factory=list,
                help="Read task from generator",
                min=1
            ),
            stdin: bool = typer.Option(False, "--stdin", help="Read task from stdin"),
        ):
            self._read_command(jsonl, gen, stdin)
        
        @self.cli.command("run")
        def run():
            self._interactive_mode()

        @self.cli.command("print")
        def print():
            self._print()
        
        @self.cli.command("len")
        def len():
            self._len()
        
        @self.cli.command("find")
        def find(id: str = typer.Argument(..., help="ID задачи для поиска")):
            self._find(id)
        
        @self.cli.command("filter-status")
        def filter_status(status: str = typer.Argument(..., help="Статус для фильтрации (ожидает, в процессе, выполнено)")):
            self._filter_by_status(status)

        @self.cli.command("filter-pending")
        def filter_pending():
            self._filter_pending_and_in_progress()

        @self.cli.command("filter-complited")
        def filter_complited():
            self._filter_complited()

        @self.cli.command("filter-priority")
        def filter_priority(priority: str = typer.Argument(..., help="Приоритет для фильтрации (высокий, средний, низкий)")):
            self._filter_by_priority(priority)

    def _read_command(self, jsonl: List[Path], gen: List[int], stdin: bool) -> None:
        """Чтение задач из разных источников"""
        sources: list[Any] = []

        if stdin:
            sources.append(StdinSource())

        for path in jsonl:
            sources.append(JsonSource(path))

        for count in gen:
            sources.append(GenSource(count))
        
        try:
            inbox = InboxApp(sources)
            task_count = 0
            for task in inbox.iter_task():
                task_count += 1
                self.queue.add(task)
                logging_result(True, id=task.id)
        except Exception as e:
            logging_result(False, error_text=str(e))
        
        typer.echo(f"Загружено задач: {task_count}")
        
    def _print(self) -> None:
        """Печать всех задач"""
        for num, task in enumerate(self.queue, start=1):
            typer.echo(f"{num}: {task}")
    
    def _len(self) -> None:
        """Количесво всех задач"""
        typer.echo(f"Всего задач: {len(self.queue)}")

    def _find(self, id: str) -> None:
        """Найти задачу по id"""
        typer.echo(f"Задача '{id}' {'существует' if id in self.queue else 'не существует'}")

    def _filter_by_status(self, status: str) -> None:
        """Фильтрация задач по статусу"""
        try:
            tasks = list(self.queue.filter_by_status(status))
            for num, task in enumerate(tasks, start=1):
                typer.echo(f"{num}: {task}")
                typer.echo()
        except Exception as e:
            typer.echo(str(e))

    def _filter_pending_and_in_progress(self) -> None:
        """Показать задачи в статусе PENDING и IN_PROGRESS"""
        for num, task in enumerate(self.queue.filter_pending_and_in_progress(), start=1):
            typer.echo(f"{num}: {task}")
            typer.echo()
    
    def _filter_complited(self) -> None:
        """Показать задачи в статусе COMPLITED"""
        for num, task in enumerate(self.queue.filter_by_status('выполнено'), start=1):
            typer.echo(f"{num}: {task}")
            typer.echo()
        
    def _filter_by_priority(self, priority: str) -> None:
        """Фильтрация задач по приоритету"""
        try:
            tasks = list(self.queue.filter_by_priority(priority))
            for num, task in enumerate(tasks, start=1):
                typer.echo(f"{num}: {task}")
                typer.echo()
        except Exception as e:
            typer.echo(str(e))

    def _interactive_mode(self) -> None:
        """Интерактивный режим"""
        typer.echo("Вход в интерактивный режим")

        runner = CliRunner()

        while True:
            try:
                command = input("tasks_cli_run> ").strip()

                if command == 'exit':
                    print("Выход из интерактивного режима")
                    break
                elif command == 'run':
                    continue
                elif not command:
                    continue

                args = shlex.split(command)

                result = runner.invoke(self.cli, args, catch_exceptions=False)

                if result.output:
                    typer.echo(result.output.strip())

                if result.exception:
                    logging_result(False, id=None, error_text=f"Ошибка: {result.exception}")
                    typer.echo(f"Ошибка: {result.exception}")

            except KeyboardInterrupt:
                print("Выход")
                break
            except Exception as e:
                logging_result(False, id=None, error_text=f"Ошибка: {e}")
                typer.echo(f"Ошибка: {e}")
    
    def start(self) -> None:
        """Запустить"""
        self.cli()



