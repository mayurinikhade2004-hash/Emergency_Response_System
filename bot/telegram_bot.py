import telebot

from database.db import save_emergency
from sheets.google_sheet import save_to_sheet

TOKEN = "8918955249:AAFdx4mJt6O2GciPngV5IqXIdMt60fvLjsM"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):

    bot.reply_to(
        message,
        "Send Emergency in format:\nFire, Nagpur"
    )

@bot.message_handler(func=lambda message: True)
def emergency(message):

    text = message.text

    if "," not in text:

        bot.reply_to(
            message,
            "Invalid Format\nUse:\nFire, Nagpur"
        )

        return

    emergency_type, location = map(
        str.strip,
        text.split(",", 1)
    )

    priority = "LOW"

    if emergency_type.lower() == "fire":
        priority = "HIGH"

    elif emergency_type.lower() == "accident":
        priority = "MEDIUM"

    elif emergency_type.lower() == "medical":
        priority = "HIGH"

    try:

        save_emergency(
    message.from_user.first_name,
    emergency_type,
    location,
    priority
)

        save_to_sheet(
    message.from_user.first_name,
    emergency_type,
    location,
    priority
)

        bot.reply_to(
            message,
            f"""
Emergency Recorded Successfully

Type: {emergency_type}
Location: {location}
Priority: {priority}
"""
        )

    except Exception as e:

        bot.reply_to(
            message,
            str(e)
        )

def main():

    print("Bot Started...")

    bot.infinity_polling()

if __name__ == "__main__":
    main()