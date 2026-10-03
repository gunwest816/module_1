CORRECT_CARD = "4441"
CORRECT_PIN = "7421"

max_attempts = 3
is_authorized = False

for attempt in range(1, max_attempts + 1):
    card_input = input("Введіть останні 4 цифри картки: ")
    pin_input = input("Введіть PIN-код: ")

    if card_input == CORRECT_CARD and pin_input == CORRECT_PIN:
        print("\nАвторизація успішна!")
        is_authorized = True
        break
    else:
        attempts_left = max_attempts - attempt
        if attempts_left > 0:
            print(f"Помилка! Неправильна картка або PIN. Залишилось спроб: {attempts_left}\n")

if not is_authorized:
    print("\nКартку заблоковано через підозрілу активність!")
    exit()  
    
balance = 1000.0

while True:
    print("\n--- МЕНЮ ОПЕРАЦІЙ ---")
    print("1. Перевірка балансу")
    print("2. Зняття готівки")
    print("3. Поповнення рахунку")
    print("4. Вихід")

    choice = input("Оберіть дію (1-4): ")

    if choice == "1":
        print(f"\nВаш поточний баланс: {balance:.2f} грн")

    elif choice == "2":
        amount = float(input("Введіть суму для зняття: "))
        if amount > 0 and amount <= balance:
            balance -= amount
            print(f"Успішно знято {amount:.2f} грн. Залишок: {balance:.2f} грн")
        else:
            print("Помилка! Некоректна сума або недостатньо коштів на рахунку.")

    elif choice == "3":
        amount = float(input("Введіть суму поповнення: "))
        if amount > 0:
            balance += amount
            print(f"Рахунок поповнено на {amount:.2f} грн. Новий баланс: {balance:.2f} грн")
        else:
            print("Помилка! Сума поповнення має бути більшою за 0.")

    elif choice == "4":
        print("\nДякуємо, що скористалися нашими послугами! До побачення.")
        break

    else:
        print("Невідома команда! Будь ласка, оберіть пункт від 1 до 4.")