# Лабораторная работа 2, семестр 2, python.

```
 git clone https://github.com/DariEFAL/sem-2-python-lab-1.git
 cd sem-2-python-lab-1
 uv venv
 source .venv/bin/activate
 (Для windows: .venv\Scripts\Activate.ps)

 Установка зависимостей:
 uv pip install -e .

 Вызов тестов: 
 pytest tests -v

 Вызов программы: python -m src.main run  #вызывает интерактивный режим
 tasks_cli_run> --help   #выведит все команды
```

# Источники задач:
* jsonl: read --jsonl *путь у файлу*
* stdin: read --stdin
    Пользователь вводит строго сначала имя поля, потом его значение через "=". 
    А между полями " ;; ": text=текст ;; priority=приоритет ;; status=статус. Чтобы закончить ввод ввести cntr+D.
* genirator: read --gen *кол-во задач для генирации*

# Все команды для интерактивного режима
* read *источники*
* print
* len
* find *id*
* filter-status *статус*
* filter-pending
* filter-complited
* filter-priority *приоритет*
* exit


