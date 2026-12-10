import sys
import re
import json
import os

MENU = """
1. Введите данные о расходе
2. Показать данные о расходе
3. Показать сумму расходов
4. Удалить расход
5. Редактировать расход
6. Выход из программы
"""

DATA_FILE = "expenses.json"

def show_menu():
    print(MENU)

def load_data(path):
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list):
            print("Файл повреждён: ожидается список расходов.")
            return []
        return data
    except (json.JSONDecodeError, OSError) as e:
        print(f"Не удалось прочитать {path}: {e}")
        return []
    
def save_data(items, path):
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=4)
    except OSError as e:
        print(f"Не удалось сохранить {path}: {e}")


def prompt(message):
    return input(message).strip()

def add_data(items):
    raw = prompt("Введите данные о расходе (категорию и сумму через пробел): ")
    raw = raw.split()
    if len(raw) != 2:
        print("Ошибка: введите категорию и сумму через пробел.")
        return
    try:
        amount = float(raw[1])
    except ValueError:
        print("Ошибка: сумма должна быть числом.")
        return
    if amount <= 0:
        print("Ошибка: сумма должна быть положительной.")
        return
    try:
        name = str(raw[0])
        if not re.fullmatch(r"[A-Za-zА-Яа-яЁё\- ]+", name):
            print("Ошибка: категория должна содержать только буквы.")
            return
    except ValueError:
        print("Ошибка: категория должна быть строкой.")
        return
    expense = {"категория": name, "сумма": amount}
    items.append(expense)
    save_data(items, DATA_FILE)
    print("Данные о расходе добавлены:", expense)

def show_expenses(items):
    if not items:
        print("Расходов пока нет.")
        return
    total = 0.0
    for e in items:
        print(f"{e['категория']}: {e['сумма']}")

def show_sum(items):
    total = sum(e['сумма'] for e in items)
    print(f"Общая сумма расходов: {total}")

def delete_expense(items):
    if not items:
        print("Расходов пока нет.")
        return
    for i, e in enumerate(items):
        print(f"{i + 1}. {e['категория']}: {e['сумма']}")
    try:
        index = int(prompt("Введите номер расхода для удаления: ")) - 1
        if 0 <= index < len(items):
            removed = items.pop(index)
            save_data(items, DATA_FILE)
            print(f"Удалён расход: {removed}")
        else:
            print("Ошибка: неверный номер.")
    except ValueError:
        print("Ошибка: введите корректный номер.")

def edit_expenses(items):
    if not items:
        print("Расходов пока нет.")
        return
    for i, e in enumerate(items):
        print(f"{i + 1}. {e['категория']}: {e['сумма']}")
    try:
        index = int(prompt("Введите номер расхода для редактирования: ")) - 1
        if 0 <= index < len(items):
            raw = prompt("Введите новые данные о расходе (категорию и сумму через пробел): ")
            raw = raw.split()
            if len(raw) != 2:
                print("Ошибка: введите категорию и сумму через пробел.")
                return
            try:
                amount = float(raw[1])
            except ValueError:
                print("Ошибка: сумма должна быть числом.")
                return
            if amount <= 0:
                print("Ошибка: сумма должна быть положительной.")
                return
            try:
                name = str(raw[0])
                if not re.fullmatch(r"[A-Za-zА-Яа-яЁё\- ]+", name):
                    print("Ошибка: категория должна содержать только буквы.")
                    return
            except ValueError:
                print("Ошибка: категория должна быть строкой.")
                return
            items[index] = {"категория": name, "сумма": amount}
            save_data(items, DATA_FILE)
            print(f"Расход обновлён: {items[index]}")
        else:
            print("Ошибка: неверный номер.")
    except ValueError:
        print("Ошибка: введите корректный номер.")




items = []
while True:
    items = load_data(DATA_FILE)
    show_menu()
    prompt_value = prompt(message = "Введите номер пункта меню: ")
    if prompt_value == "1":
        add_data(items)
    elif prompt_value == "2":
        show_expenses(items)
    elif prompt_value == "3":
        show_sum(items)
    elif prompt_value == "4":
        delete_expense(items)
    elif prompt_value == "5":
        edit_expenses(items)
    elif prompt_value == "6":
        print("Выход из программы.")
    
        sys.exit()
    
    elif prompt_value not in ["1", "2", "3", "4", "5", "6"]:
        print("Ошибка: введите корректный номер пункта меню.")