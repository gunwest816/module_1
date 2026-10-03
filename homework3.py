backpack = [
    {"item": "зілля лікування", "type": "спорядження", "quantity": 3},
    {"item": "залізний меч", "type": "зброя", "quantity": 1},
    {"item": "смолоскип", "type": "спорядження", "quantity": 2},
]
print("=== Початковий вміст рюкзака ===")
for item in backpack:
    print(f"• {item['item']} ({item['type']}) — {item['quantity']} шт.")

print("\n=== Додавання нового предмета ===")
new_name = input("Введи назву предмета: ").strip().lower()
new_type = input("Введи тип предмета: ").strip().lower()
new_quantity = int(input("Введи кількість: ").strip())

item_found = False
for item in backpack:
    if item["item"] == new_name and item["type"] == new_type:
        item["quantity"] += new_quantity
        item_found = True
        break

if not item_found:
    backpack.append({
        "item": new_name,
        "type": new_type,
        "quantity": new_quantity,
    })

print("\n=== Оновлений вміст рюкзака ===")
for item in backpack:
    print(f"• {item['item']} ({item['type']}) — {item['quantity']} шт.")

total_capacity = 0
for item in backpack:
    total_capacity += item["quantity"]
print(f"\nЗагальна кількість одиниць предметів у рюкзаку: {total_capacity}")

print("\n=== Пошук предмета ===")
search_query = input("Введи назву предмета для пошуку: ").lower().strip()
found_item = None

for item in backpack:
    if item["item"] == search_query:
        found_item = item
        break

if found_item:
    print(
        f"Знайдено! Предмет: {found_item['item']} | Тип:"
        f" {found_item['type']} | Кількість: {found_item['quantity']} шт."
    )
else:
    print("Такого предмета немає в рюкзаку.")

total_equipment = sum(
    item["quantity"] for item in backpack if item["type"] == "спорядження"
)
print(f"Загальна кількість спорядження: {total_equipment} шт.")
