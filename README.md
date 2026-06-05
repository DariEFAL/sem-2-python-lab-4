# Лабораторная работа 4, семестр 2, python - Асинхронный исполнитель задач
## Установка
```
 git clone https://github.com/DariEFAL/sem-2-python-lab-4.git
 cd sem-2-python-lab-4
 uv venv
 source .venv/bin/activate
 (Для windows: .venv\Scripts\Activate.ps)

 Установка зависимостей:
 uv pip install -e .

 Вызов тестов: 
 pytest tests -v
```

## Вызов программы
```
Справка
python -m src.main --help

Демонстрация асинхронности
python -m src.main demo

Генерация 10 задач
python -m src.main run --gen 10

С указанием количества воркеров
python -m src.main run --gen 20 --workers 5

С обработчиком задержки (эмуляция API)
python -m src.main run --gen 10 --handler-type delay

Комбинация: задержка + 3 воркера
python -m src.main run --gen 15 --handler-type delay --workers 3
```

## Источники задач
* Генератор (--gen)
```
python -m src.main run --gen 5
python -m src.main run --gen 100 --workers 4
```

* JSONL файл (--jsonl)
```
Один файл
python -m src.main run --jsonl tasks.jsonl

Несколько файлов
python -m src.main run --jsonl tasks1.jsonl --jsonl tasks2.jsonl

# С генератором
python -m src.main run --jsonl tasks.jsonl --gen 5
```

* Стандартный ввод (--stdin)  
Формат ввода  
text=Купить продукты ;; priority=высокий  
text=Сделать домашку ;; priority=средний ;; status=в процессе  
text=Позвонить маме  
(пустая строка для завершения)  
```
python -m src.main run --stdin
```

## Типы обработчиков
* PrintHandler (по умолчанию) - Выводит информацию о задаче в консоль
```
python -m src.main run --gen 5 --handler-type print
```
* DelayHandler - Эмулирует API запрос с задержкой 2 секунды. Обрабатывает только задачи с высоким приоритетом
```
python -m src.main run --gen 10 --handler-type delay --workers 3
```

## Все параметры команды run
| Параметр | Описание | По умолчанию |
|---------|-----------|--------|
| --jsonl |	Путь к JSONL файлу | - |
| --gen | Количество генерируемых задач |	- |
| --stdin |	Читать из stdin | False |
| --workers | Количество воркеров | 3 |
| --handler-type | Тип обработчика (print/delay) | print |

## Логи сохраняются в tasks.log