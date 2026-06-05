import asyncio
from pathlib import Path
from typing import List, Optional

import typer

from src.contracts.task import Task
from src.handlers import PrintHandler, DelayHandler
from src.executor import AsyncTaskExecutor
from src.sources import AsyncGenSource, AsyncJsonlSource


app = typer.Typer(help="Асинхронный исполнитель задач")


async def load_tasks_from_sources(
    jsonl_paths: List[Path],
    gen_count: Optional[int],
    use_stdin: bool
) -> List[Task]:
    """
    Асинхронно загрузить задачи из различных источников.
    """
    tasks = []
    
    for path in jsonl_paths:
        source = AsyncJsonlSource(path)
        async for task in source.get_tasks():
            tasks.append(task)
    
    if gen_count:
        source = AsyncGenSource(gen_count)
        async for task in source.get_tasks():
            tasks.append(task)
    
    if use_stdin:
        print("\nВведите задачи в формате: text=текст ;; priority=приоритет")
        print("Для завершения введите пустую строку")
        
        line_number = 1
        while True:
            line = input(f"Задача {line_number}: ").strip()
            if not line:
                break
            
            try:
                parts = line.split(" ;; ")
                task_data = {}
                
                for part in parts:
                    if "=" not in part:
                        continue
                    key, value = part.split("=", 1)
                    if key in ("text", "priority", "status"):
                        task_data[key] = value
                
                if "text" not in task_data:
                    print(f"  Ошибка: отсутствует поле 'text'")
                    line_number += 1
                    continue
                
                task = Task(
                    text=task_data.get("text"),
                    priority=task_data.get("priority"),
                    status=task_data.get("status")
                )
                tasks.append(task)
                print(f"  Задача {task.id} добавлена")
                
            except Exception as e:
                print(f"  Ошибка: {e}")
            
            line_number += 1
    
    return tasks


@app.command("run")
def run_async(
    jsonl: List[Path] = typer.Option(
        default_factory=list,
        help="JSONL файлы с задачами",
        exists=True,
        dir_okay=False,
        readable=True,
    ),
    gen: Optional[int] = typer.Option(None, help="Количество генерируемых задач"),
    stdin: bool = typer.Option(False, "--stdin", help="Читать задачи из stdin"),
    workers: int = typer.Option(3, help="Количество воркеров"),
    handler_type: str = typer.Option("print", help="Тип обработчика (print, delay)")
):
    """
    Запустить асинхронную обработку задач.
    """
    
    if not jsonl and not gen and not stdin:
        typer.echo("Ошибка: Укажите хотя бы один источник задач (--jsonl, --gen или --stdin)")
        raise typer.Exit(1)

    if handler_type == "print":
        handlers = [PrintHandler()]
    elif handler_type == "delay":
        handlers = [DelayHandler()]
    else:
        typer.echo(f"Ошибка: Неизвестный обработчик '{handler_type}'")
        raise typer.Exit(1)
    
    async def main():
        typer.echo("Загрузка задач из источников...")
        
        tasks = await load_tasks_from_sources(jsonl, gen, stdin)
        
        if not tasks:
            typer.echo("Нет задач для обработки")
            return
        
        typer.echo(f"Загружено задач: {len(tasks)}")

        executor = AsyncTaskExecutor(handlers, workers_count=workers)
        
        typer.echo("Добавление задач в очередь...")
        for task in tasks:
            await executor.add_task(task)
        
        typer.echo(f"Размер очереди: {len(executor.queue)}")
        typer.echo(f"Запуск обработки с {workers} воркерами...")
        
        await executor.run()
        
        typer.echo("\nВсе задачи обработаны")
    
    asyncio.run(main())


@app.command("demo")
def demo():
    """Демонстрация работы асинхронности."""
    
    async def show_async():
        print("\nДемонстрация асинхронности:")
        print("-" * 40)
        
        async def task_delay(name: str, delay: float):
            print(f"  Задача '{name}' начата (займет {delay} сек)")
            await asyncio.sleep(delay)
            print(f"  Задача '{name}' завершена")
            return name
        
        import time
        start = time.time()
        
        results = await asyncio.gather(
            task_delay("Задача 1 (3 сек)", 3),
            task_delay("Задача 2 (2 сек)", 2),
            task_delay("Задача 3 (1 сек)", 1),
        )
        
        elapsed = time.time() - start
        
        print("-" * 40)
        print(f"Результаты: {', '.join(results)}")
        print(f"Общее время: {elapsed:.1f} секунд")
        print("(При синхронном выполнении заняло бы 6 секунд)")
    
    asyncio.run(show_async())


def run_cli():
    """Точка входа для CLI."""
    app()


if __name__ == "__main__":
    run_cli()