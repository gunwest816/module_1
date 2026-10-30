
import random
tasks = []
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%"
password = ""

for i in range(10):
    password += random.choice(characters)

print("Згенерований пароль:", password)

def check_password_strength(password):
    has_digit = False
    has_upper = False
    for char in password:
        if char.isdigit():
            has_digit = True
        if char.isupper():
            has_upper = True
    if len(password) >= 8 and has_digit and has_upper:
        return "надійний"
    elif len(password) >= 6:
        return "середній"
    else:
        return "слабкий"


def set_master_password():
    master_password = input("Введіть мастер-пароль: ")
    if len(master_password) < 8:
        print("Мастер-пароль должен быть не менее 8 символов")
        return None
    return master_password

def login_gate(master_password):
    print("\nВхід до Менеджера задач.")
    for i in range(3):
        if i > 0:
            print(f"Невірний пароль! Залишилося спроб: {3 - i}")
        entered = input("Введи пароль: ")
        if entered == master_password:
            print("Пароль правильний. Ласкаво просимо!")
            break
        else:
            print("Невірний пароль, спробуй ще раз.")
    if i == 2:
        print("Доступ заблоковано через підозрілу активність!")
        return False
    return True

def change_master_password(master_password):
    """Повертає новий пароль, а якщо зміна не вдалася - старий."""
    # підтвердження поточного пароля, не більше 2 спроб
    for attempt in range(1, 3):
        entered = input("Введіть поточний пароль: ")
        if entered == master_password:
            break
        print(f"Невірний пароль! Залишилося спроб: {2 - attempt}")
    else:
        print("Зміну пароля скасовано. Старий пароль збережено.")
        return master_password

    # перевірка надійності нового пароля
    new_password = input("Введіть новий пароль: ")
    if check_password_strength(new_password) == "слабкий":
        print("Помилка: новий пароль занадто слабкий. Старий пароль збережено.")
        return master_password

    print("Пароль успішно змінено.")
    return new_password

def show_menu():
    print("\nМеню:")
    print("1. Додати нове завдання")
    print("2. Переглянути список завдань")
    print("3. Видалити завдання")
    print("4. Вийти")
    print("5. Змінити мастер-пароль")
    return input("Виберіть опцію: ")

def add_task():
    text = input("Введіть текст завдання: ")
    tasks.append({"text": text, "completed": False})
    print(f"Завдання '{text}' додано.")

def view_tasks():
    if not tasks:
        print("Немає завдань.")
    else:
        print("\nСписок завдань:")
        for i, task in enumerate[Any](tasks,start=1):
            status = "✓" if task["completed"] else "✗"
            print(f"{i}. {task['text']} [{status}]")

def delete_task():
    if not tasks:
        print("Немає завдань.")
    else:
        view_tasks()
        try:
            index = int(input("Введіть номер завдання для видалення: ")) - 1
            if 0 <= index < len(tasks):
                tasks.pop(index)
        except ValueError:
            print("Введіть числове значення.")
            
def main():
    master_password = set_master_password()
    login_gate(master_password)
    while True:
        choice = show_menu()
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("Ви вийшли з програми.")
            break
        else:
            print("Невірний вибір. Спробуйте ще раз.")