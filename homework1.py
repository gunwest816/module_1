item_name = input("Введіть назву товару: ")
price = float(input("Введіть ціну товару: "))
quantity = int(input("Введіть кількість товару: "))

total = price * quantity



print(f"Товар: {item_name}. До сплати: {total} грн.")
