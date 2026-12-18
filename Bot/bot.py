from email.mime import message
import json

import random   

import telebot

from config import BOT_TOKEN
from telebot import types

MINIAPP_URL = "https://gunwest816.github.io/MiniApp/index.html"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=["app"])
def handle_app(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    web_app = types.WebAppInfo(url=MINIAPP_URL)
    button = types.KeyboardButton(text="Відкрити екран асистента 🗺️", web_app=web_app)
    markup.add(button)
    bot.send_message(
        message.chat.id,
        "Тисни кнопку нижче, щоб відкрити свій персональний екран провідника:",
        reply_markup=markup
    )
    
@bot.message_handler(content_types=["web_app_data"])
def handle_web_app_data(message):
    raw_data = message.web_app_data.data
    payload = json.loads(raw_data)

    payload = json.loads(message.web_app_data.data)

    if payload.get("type") == "quest":
        ...
    elif payload.get("type") == "inventory":
        items = payload.get("items", [])

        if items:
            formatted_items = "\n• ".join(str(item) for item in items)
            text = (
                "🎒 *Твоє спорядження з наплічника:*\n"
                f"• {formatted_items}"
            )
        else:
            text = "🎒 Наплічник порожній — спорядження не знайдено."
    if payload.get("type") == "quest":
        task = payload.get("task", "")
        reply = (
            f"🧭 Провідник зафіксував твій вибір із застосунку!\n\n"
            f"Активне завдання:\n«{task}»\n\n"
            f"Вирушай у дорогу! Бажаю успіху."
        )
    else:
        reply = "Отримано дані невідомого формату з застосунку."

    bot.send_message(message.chat.id, reply)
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
    "/riddle - розгадати загадку провідника\n"
    "/dice - кинути кубик долі\n\n"
    "Або просто напиши мені будь-яке повідомлення!"
)

    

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


@bot.message_handler(commands=["quest"])
def handle_quest(message):
    task = random.choice(QUEST_TASKS)
    bot.send_message(message.chat.id, task)


@bot.message_handler(commands=["inventory"])
def handle_inventory(message):
    items = random.sample(INVENTORY_POOL, 3)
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
    text = (message.text or "").lower()
    for word, reply in MOOD_REPLIES.items():
        if word in text:
            bot.send_message(message.chat.id, reply)
            return
    reply = random.choice(DEFAULT_REPLIES)
    bot.send_message(message.chat.id, reply)


if __name__ == "__main__":
    print("Bot is running...")
    bot.polling()