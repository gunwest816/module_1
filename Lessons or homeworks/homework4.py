quests = [
    {"title": "Очистити підвал від щурів", "reward": 50, "status": "виконано"},
    {"title": "Знайти загублений амулет", "reward": 120, "status": "в процесі"},
    {"title": "Перемогти лісового троля", "reward": 300, "status": "в процесі"},
]


def print_quests(quests_list):
    print("\n--- Журнал квестів ---")
    for q in quests_list:
        checkbox = "[x]" if q["status"] == "виконано" else "[ ]"
        print(f"{checkbox} {q['title']} — нагорода: {q['reward']} монет")


def get_int_input(prompt):
    while True:
        try:
            val = int(input(prompt))
            return val
        except ValueError:
            print("Помилка! Введіть ціле число.")


def add_quest(quests_list):
    print("\n--- Додавання нового квесту ---")
    title = input("Введіть назву квесту: ").strip().lower() 
    reward = get_int_input("Введіть кількість монет (нагорода): ")
    new_quest = {"title": title, "reward": reward, "status": "в процесі"}
    quests_list.append(new_quest)
    print(f"Квест '{title}' успішно додано!")


def complete_quest(quests_list, title):
    search_title = title.strip().lower()
    for q in quests_list:
        if q["title"].lower() == search_title:
            q["status"] = "виконано"
            return True
    return False


def calculate_total_reward(quests_list):
    total = sum(q["reward"] for q in quests_list if q["status"] == "виконано")
    return total


def main():
    print("=== ПОЧАТКОВИЙ СПИСОК КВЕСТІВ ===")
    print_quests(quests)

    add_quest(quests)

    print("\n--- Завершення квесту ---")
    completed_title = input(
        "Введіть назву квесту, який ви щойно завершили: "
    )
    if complete_quest(quests, completed_title):
        print("Статус квесту успішно змінено на 'виконано'!")
    else:
        print("Квест із такою назвою не знайдено.")

    print("\n=== ОНОВЛЕНИЙ ЖУРНАЛ ===")
    print_quests(quests)

    total_gold = calculate_total_reward(quests)
    print(f"\nЗагальна сума заробленого золота: {total_gold} монет")


if __name__ == "__main__":
    main()