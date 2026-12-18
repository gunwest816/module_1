from email.mime import message
import json
import os
import random

import telebot
from telebot import types

from config import BOT_TOKEN

try:
    from storage import load_users_data, save_users_data
except ImportError:
    USERS_DATA_FILE = "users_data.json"

    def load_users_data():
        if not os.path.exists(USERS_DATA_FILE):
            return {}
        with open(USERS_DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    def save_users_data(data):
        with open(USERS_DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)


MINIAPP_URL = "https://gunwest816.github.io/MiniApp/index.html"

bot = telebot.TeleBot(BOT_TOKEN)
users_data = load_users_data()


def get_or_create_user(users_data, message):
    user_id = str(message.from_user.id)
    if user_id not in users_data:
        users_data[user_id] = {
            "first_name": message.from_user.first_name or "",
            "state": "idle",
            "completed_quests": 0,
            "current_quest": None,
            "inventory": [],
        }
    return users_data[user_id]


GUIDE_REPLIES = [
    "Привіт! Я тут, щоб допомогти тобі в подорожі. Якщо ти втратився, просто напиши 'покажи шлях' і я покажу тобі, куди йти.",
    "Якщо ти запізнюєшся, напиши 'я запізнююся' і я допоможу тобі встигнути на поїзд.",
    "Якщо ти зіпсував рюкзак, напиши 'я зіпсував рюкзак' і я допоможу тобі відкрити його.",
]

HELP_TEXT = (
    "📜 Що вміє твій провідник:\n"
    "/start - познайомитися з провідником\n"
    "/help - показати цю довідку\n"
    "/app - відкрити екран асистента 🗺️\n"
    "/quest - отримати завдання на подорож\n"
    "/inventory - переглянути наплічник\n"
    "/progress - переглянути свій прогрес\n"
    "/riddle - розгадати загадку провідника\n"
    "/dice - кинути кубик долі\n\n"
    "Або просто напиши мені будь-яке повідомлення!"
)

DEFAULT_REPLIES = [
    "Привіт!",
    "Як справи?",
    "До побачення!",
]

MOOD_REPLIES = {
    "втомився": "Присядь біля вогнища. Дорога почекає, поки ти відновиш сили.",
    "радію": "Твоя радість світить яскравіше за ліхтар. Ходімо далі з легким серцем!",
    "боюся": "Страх — лише тінь. Я поруч, тримай ліхтар і не озирайся.",
}

QUEST_TASKS = [
    "Знайди стежку крізь туманний ліс і запали три старі ліхтарі на перехресті.",
    "Переправся через нічну річку, поки міст ще пам'ятає твоє ім'я.",
    "Розбуди вартового вежі одним словом, яке не можна вимовити двічі.",
    "Відшукай загублену карту в руїнах і познач на ній шлях до вогнища.",
    "Проведи мандрівника повз тихі камені, не озираючись на шепіт за спиною.",
]

INVENTORY_POOL = [
    "ліхтар провідника",
    "карта без краю",
    "амулет тиші",
    "ключ від нічної брами",
    "фляга з теплою водою",
    "компас, що вказує на вогнище",
]

RIDDLES = [
    "Я не маю ніг, але завжди в дорозі, веду мандрівників крізь ліси й гори, але сам залишаюся на місці. Що я? (Шлях / Стежка)",
    "У мене є міста, але немає будинків; є гори, але немає дерев; є вода, але немає риби. Що я? (Карта)",
    "Мене беруть у кожну мандрівку: чим більше в мене покладеш, тим важчим я стаю, але без мене в дорозі ніяк. Що я? (Рюкзак)",
    "Я завжди показую на північ, навіть якщо ти заблукав у найтемнішому лісі. Що я? (Компас)",
]


@bot.message_handler(commands=["start"])
def handle_start(message):
    record = get_or_create_user(users_data, message)
    record["first_name"] = message.from_user.first_name or record.get("first_name", "")

    completed = record.get("completed_quests", 0)
    inventory = record.get("inventory", [])

    if completed > 0 or len(inventory) > 0:
        reply = (
            f"З поверненням, {record['first_name'] or 'мандрівнику'}!\n"
            f"Виконано квестів: {completed}\n"
            f"Предметів у наплічнику: {len(inventory)}"
        )
    else:
        reply = (
            f"Привіт, {record['first_name'] or 'мандрівнику'}! Я — твій провідник у пригоді.\n"
            "Напиши /help, щоб побачити доступні команди."
        )

    save_users_data(users_data)
    bot.send_message(message.chat.id, reply)


@bot.message_handler(commands=["help"])
def handle_help(message):
    bot.send_message(message.chat.id, HELP_TEXT)


@bot.message_handler(commands=["app"])
def handle_app(message):
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(
        types.InlineKeyboardButton(
            text="Відкрити екран асистента 🗺️",
            web_app=types.WebAppInfo(url=MINIAPP_URL),
        )
    )
    bot.send_message(
        message.chat.id,
        "Відкрий екран асистента:",
        reply_markup=keyboard,
    )

@bot.message_handler(commands=["progress"])
def handle_progress(message):
    record = get_or_create_user(users_data, message)
    name = record.get("first_name") or message.from_user.first_name or "мандрівнику"
    completed = record.get("completed_quests", 0)
    inventory = record.get("inventory", [])

    if inventory:
        items_str = "\n".join(f"- {item}" for item in inventory)
    else:
        items_str = "поки порожньо"

    text = (
        f"📊 Прогрес мандрівника {name}:\n"
        f"🏆 Виконано квестів: {completed}\n"
        f"🎒 Наплічник:\n{items_str}"
    )
    bot.send_message(message.chat.id, text)
    
@bot.message_handler(content_types=["web_app_data"])
def handle_web_app_data(message):
    raw_data = message.web_app_data.data
    payload = json.loads(raw_data)
    data_type = payload.get("type")

    record = get_or_create_user(users_data, message)

    if data_type == "quest":
        task = payload.get("task", "")
        record["current_quest"] = task
        record["state"] = "waiting_for_report"
        save_users_data(users_data)
        reply = (
            "🧭 Провідник зафіксував твій вибір із застосунку!\n\n"
            f"Активне завдання:\n«{task}»\n\n"
            "Вирушай у дорогу! Коли виконаєш — надішли звіт у чат."
        )
        bot.send_message(message.chat.id, reply)
    elif data_type == "inventory":
        items = payload.get("items", [])
        record["inventory"] = list(items)
        save_users_data(users_data)
        if items:
            formatted_items = "\n• ".join(str(item) for item in items)
            reply = (
                "🎒 *Твоє спорядження з наплічника:*\n"
                f"• {formatted_items}"
            )
        else:
            reply = "🎒 Наплічник порожній — спорядження не знайдено."
        bot.send_message(message.chat.id, reply, parse_mode="Markdown")
    else:
        bot.send_message(message.chat.id, "Отримано дані невідомого формату з застосунку.")


@bot.message_handler(commands=["quest"])
def handle_quest(message):
    record = get_or_create_user(users_data, message)
    task = random.choice(QUEST_TASKS)
    record["current_quest"] = task
    record["state"] = "waiting_for_report"
    save_users_data(users_data)
    bot.send_message(
        message.chat.id,
        f"🧭 Нове завдання:\n«{task}»\n\nНадішли звіт у чат, коли виконаєш його!",
    )


@bot.message_handler(commands=["inventory"])
def handle_inventory(message):
    record = get_or_create_user(users_data, message)
    items = random.sample(INVENTORY_POOL, 3)
    record["inventory"] = items
    save_users_data(users_data)
    inventory = "\n".join(f"- {item}" for item in items)
    bot.send_message(message.chat.id, f"Твій інвентар:\n{inventory}")


@bot.message_handler(commands=["riddle"])
def handle_riddle(message):
    riddle = random.choice(RIDDLES)
    bot.send_message(message.chat.id, f"🧩 Загадка провідника:\n{riddle}")


@bot.message_handler(commands=["dice"])
def handle_dice(message):
    roll = random.randint(1, 6)
    bot.send_message(message.chat.id, f"🎲 Кубик долі показав: {roll}! Твоя удача зростає.")


@bot.message_handler(func=lambda message: True)
def handle_any_message(message):
    record = get_or_create_user(users_data, message)

    if record.get("state") == "waiting_for_report" and record.get("current_quest"):
        completed_task = record["current_quest"]
        record["completed_quests"] = record.get("completed_quests", 0) + 1
        record["current_quest"] = None
        record["state"] = "idle"
        save_users_data(users_data)
        bot.send_message(
            message.chat.id,
            f"✅ Звіт прийнято! Квест зараховано:\n«{completed_task}»\n"
            f"Усього виконано квестів: {record['completed_quests']}",
        )
        return

    text = (message.text or "").lower()
    for word, reply in MOOD_REPLIES.items():
        if word in text:
            bot.send_message(message.chat.id, reply)
            return

    reply = random.choice(GUIDE_REPLIES)
    bot.send_message(message.chat.id, reply)


if __name__ == "__main__":
    print("Bot is running...")
    bot.polling()