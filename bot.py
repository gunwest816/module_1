import random

import telebot

from config import BOT_TOKEN

bot = telebot.TeleBot(BOT_TOKEN)
GUIDE_REPLIES = [
    "Привіт! Я тут, щоб допомогти тобі в подорожі. Якщо ти втратився, просто напиши 'покажи шлях' і я покажу тобі, куди йти.",
    "Якщо ти запізнюєшся, напиши 'я запізнююся' і я допоможу тобі встигнути на поїзд.",
    "Якщо ти зіпсував рюкзак, напиши 'я зіпсував рюкзак' і я допоможу тобі відкрити його.",
]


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