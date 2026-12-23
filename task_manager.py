# Консольный менеджер задач.
# Данные хранятся в JSON-файле, поэтому база данных не нужна.
import json
import os
import sys

# Путь к файлу с задачами. Его можно переопределить переменной окружения TASKS_FILE.
DEFAULT_FILE = os.getenv("TASKS_FILE", "tasks.json")


def load_tasks(path=DEFAULT_FILE):
    """Читает список задач из файла. Если файла нет, возвращает пустой список."""
    # Проверяем, существует ли файл.
    if not os.path.exists(path):
        return []
    # Открываем файл и читаем JSON.
    with open(path, "r", encoding="utf-8") as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            # Если файл повреждён, начинаем с пустого списка.
            return []
    # Ожидаем список словарей.
    return data if isinstance(data, list) else []


def save_tasks(tasks, path=DEFAULT_FILE):
    """Сохраняет список задач в файл в удобном для чтения виде."""
    # ensure_ascii=False сохраняет русские буквы как есть.
    with open(path, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


def add_task(title, path=DEFAULT_FILE):
    """Добавляет новую задачу и возвращает её."""
    # Загружаем текущие задачи.
    tasks = load_tasks(path)
    # Новый номер на единицу больше максимального.
    next_id = max((task["id"] for task in tasks), default=0) + 1
    # Создаём задачу со статусом "не выполнена".
    task = {"id": next_id, "title": title.strip(), "done": False}
    # Добавляем и сохраняем.
    tasks.append(task)
    save_tasks(tasks, path)
    return task


def list_tasks(path=DEFAULT_FILE):
    """Возвращает список всех задач."""
    return load_tasks(path)


def mark_done(task_id, path=DEFAULT_FILE):
    """Отмечает задачу выполненной. Возвращает True, если задача найдена."""
    tasks = load_tasks(path)
    found = False
    # Ищем задачу с нужным номером.
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            found = True
            break
    # Сохраняем изменения только если задача найдена.
    if found:
        save_tasks(tasks, path)
    return found


def remove_task(task_id, path=DEFAULT_FILE):
    """Удаляет задачу по номеру. Возвращает True, если задача найдена."""
    tasks = load_tasks(path)
    # Оставляем все задачи, кроме удаляемой.
    remaining = [task for task in tasks if task["id"] != task_id]
    # Если длина не изменилась, задачи с таким номером не было.
    if len(remaining) == len(tasks):
        return False
    save_tasks(remaining, path)
    return True


def format_task(task):
    """Превращает задачу в строку для вывода в консоль."""
    # Для выполненных задач ставим плюс, для остальных минус.
    mark = "+" if task["done"] else "-"
    return f"{task['id']}. [{mark}] {task['title']}"


def count_done(tasks):
    """Считает, сколько задач выполнено."""
    # Складываем единицы для выполненных задач.
    return sum(1 for task in tasks if task["done"])


def summary(tasks):
    """Возвращает короткую строку со статистикой по задачам."""
    # Всего задач и сколько из них выполнено.
    total = len(tasks)
    done = count_done(tasks)
    return f"Всего: {total}, выполнено: {done}"


def main(argv=None):
    """Точка входа для командной строки."""
    # Аргументы можно передать из тестов или взять из sys.argv.
    args = list(sys.argv[1:] if argv is None else argv)
    # Без аргументов показываем подсказку.
    if not args:
        print("Команды: add <текст>, list, done <id>, remove <id>")
        return 0
    # Разбираем команду.
    command = args[0]
    if command == "add":
        # Для add нужен текст задачи.
        if len(args) < 2:
            print("Укажите текст задачи")
            return 1
        task = add_task(" ".join(args[1:]))
        print(f"Добавлена задача: {format_task(task)}")
    elif command == "list":
        # Выводим все задачи.
        tasks = list_tasks()
        for task in tasks:
            print(format_task(task))
        # В конце показываем статистику.
        print(summary(tasks))
    elif command == "done":
        # Для done нужен номер задачи.
        if len(args) < 2 or not args[1].isdigit():
            print("Укажите номер задачи")
            return 1
        if mark_done(int(args[1])):
            print("Задача отмечена выполненной")
        else:
            print("Задача не найдена")
            return 1
    elif command == "remove":
        # Для remove нужен номер задачи.
        if len(args) < 2 or not args[1].isdigit():
            print("Укажите номер задачи")
            return 1
        if remove_task(int(args[1])):
            print("Задача удалена")
        else:
            print("Задача не найдена")
            return 1
    else:
        # Неизвестная команда.
        print("Неизвестная команда")
        return 1
    return 0


if __name__ == "__main__":
    # Возвращаем код выхода в операционную систему.
    sys.exit(main())
