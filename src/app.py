import telebot
import base
import convert_currency as cc

bot = telebot.TeleBot(base.TOKEN)

base_currency = ''
target_currency  = ''

print('bot Created')

@bot.message_handler(commands=['start'])
def send_message(message):
    bot.send_message(message.chat.id, 'به بات ما خوش آمدید')


@bot.message_handler(commands=['help', 'contact'])
def send_reply(message):
    bot.reply_to(message, 'در صورت نیاز به پشتیبانی از گزینه تماس با استفاده کنید')

@bot.message_handler(commands=['news'])
def show_news(message):
    markup = telebot.types.InlineKeyboardMarkup(row_width=1)
    btn1 = telebot.types.InlineKeyboardButton(text = 'اخبار ورزشی' , url='https://varzesh3.com')
    btn2 = telebot.types.InlineKeyboardButton(text='اخبار روز' , url = 'https://entekhab.ir')
    markup.add(btn1, btn2)
    bot.send_message(message.chat.id, reply_markup=markup, text =  ' یکی از گزینه های زیر را انتخاب کنید')


@bot.message_handler(commands=['menu'])
def show_menu(message):
    print('menu')
    markup = telebot.types.ReplyKeyboardMarkup()
    btn1 = telebot.types.KeyboardButton(text = 'تماس با ما')
    btn2 = telebot.types.KeyboardButton(text= 'درباره ما')
    btn3 = telebot.types.KeyboardButton(text= 'عضویت')
    btn4 = telebot.types.KeyboardButton(text = '⬅️')
    markup.add(btn1, btn2, btn3, btn4)
    bot.send_message(message.chat.id, reply_markup=markup, text='یکی از گزینه های منوی زیر را انتخاب  کنید.')

@bot.message_handler(commands=['convert'])
def convert_currency(message):
    msg = bot.send_message(message.chat.id, 'ارز مبدا را وارد کنید')
    bot.register_next_step_handler(msg, get_base_currency)

def get_base_currency(message):
    global base_currency
    base_currency = message.text.upper()
    msg = bot.send_message(message.chat.id, 'ارز مقصد را وارد کنید')
    bot.register_next_step_handler(msg, get_target_currency)

def get_target_currency(message):
    global target_currency


    target_currency = message.text.upper()
    rate = cc.exchange_rate(base_currency, target_currency)
    bot.send_message(message.chat.id, f'نرخ تبدیل برابر است با: {rate}')






@bot.message_handler(func = lambda message:True)
def show_info(message):
    print('show info')
    if message.text == 'تماس با ما':
        email = 'support@gmail.com'
        mobile = '09123654512'
        info = f'ایمیل:{email} --- شماره تماس مستقیم:{mobile}'
        bot.send_message(message.chat.id, info)

    elif message.text == 'درباره ما':
        about = 'ََAI Based Company'
        bot.send_message(message.chat.id, about)


    elif  message.text ==  '⬅️':
        markup = telebot.types.ReplyKeyboardRemove()
        bot.send_message(message.chat.id, 'بازگشت به منوی اصلی', reply_markup=markup)


if __name__ == '__main__':
    bot.infinity_polling()