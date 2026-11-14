import telebot

from config import BOT_TOKEN

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(func=lambda message: True)
def handle_any_message(message):
    bot.send_message(message.chat.id, "Я отримав твоє повідомлення!")

if __name__ == "__main__":
    print("Bot is running...")
    bot.polling()