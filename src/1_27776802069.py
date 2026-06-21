import telebot
import base

bot = telebot.TeleBot(base.TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = telebot.types.InlineKeyboardMarkup()
    button1 = telebot.types.InlineKeyboardButton("نمایش اطلاعات", callback_data="show_info")
    button2 = telebot.types.InlineKeyboardButton("ارسال پیام", callback_data="send_message")
    button3 = telebot.types.InlineKeyboardButton("باز کردن لینک", url="https://example.com")
    markup.add(button1, button2, button3)
    bot.send_message(message.chat.id, "یکی از گزینه‌ها را انتخاب کنید:", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    if call.data == "show_info":
        bot.send_message(call.message.chat.id, "این اطلاعات نمونه است.")
    elif call.data == "send_message":
        bot.send_message(call.message.chat.id, "پیامی به شما ارسال شد!")
    # گزینه باز کردن لینک نیازی به هندلر ندارد چون مستقیماً لینک باز می‌شود.

if __name__ == '__main__':
    bot.infinity_polling()