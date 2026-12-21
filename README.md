# Список задач (консольный менеджер)

Учебный проект для лабораторных работ по Git и GitHub.
Программа хранит задачи в JSON-файле и умеет добавлять, показывать, отмечать выполненные и удалять задачи.

## Запуск

```powershell
python task_manager.py add "Сделать лабораторную"
python task_manager.py list
python task_manager.py done 1
python task_manager.py remove 1
```

По умолчанию задачи хранятся в файле `tasks.json` рядом со скриптом.
Другой файл можно указать переменной окружения `TASKS_FILE`.

## Тесты

```powershell
python -m pytest -q
```
