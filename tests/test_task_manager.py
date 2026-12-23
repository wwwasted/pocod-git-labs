# Модульные тесты менеджера задач.
import os
import sys

# Добавляем корень проекта в путь импорта.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import task_manager  # noqa: E402


def test_add_and_list(tmp_path):
    # Используем временный файл, чтобы не трогать рабочие данные.
    path = str(tmp_path / "tasks.json")
    task = task_manager.add_task("Первая задача", path)
    assert task["id"] == 1
    assert task["done"] is False
    tasks = task_manager.list_tasks(path)
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Первая задача"


def test_mark_done(tmp_path):
    # Отмечаем задачу выполненной.
    path = str(tmp_path / "tasks.json")
    task_manager.add_task("Вторая задача", path)
    assert task_manager.mark_done(1, path) is True
    assert task_manager.list_tasks(path)[0]["done"] is True


def test_remove_task(tmp_path):
    # Удаляем задачу и проверяем, что её больше нет.
    path = str(tmp_path / "tasks.json")
    task_manager.add_task("Третья задача", path)
    assert task_manager.remove_task(1, path) is True
    assert task_manager.list_tasks(path) == []
    # Повторное удаление возвращает False.
    assert task_manager.remove_task(1, path) is False


def test_format_task():
    # Проверяем формат строки.
    assert task_manager.format_task({"id": 1, "title": "Тест", "done": False}) == "1. [-] Тест"
    assert task_manager.format_task({"id": 2, "title": "Готово", "done": True}) == "2. [+] Готово"


def test_summary():
    # Проверяем подсчёт выполненных задач.
    tasks = [
        {"id": 1, "title": "Первая", "done": True},
        {"id": 2, "title": "Вторая", "done": False},
    ]
    assert task_manager.count_done(tasks) == 1
    assert task_manager.summary(tasks) == "Всего: 2, выполнено: 1"


def test_count_done_empty():
    # Пустой список задач.
    assert task_manager.count_done([]) == 0

