import telebot
import random

# Токен от BotFather
BOT_TOKEN = "8275720486:AAFoLpCYa2nqCtFawJuyJ_ZEJ9TTYvGH-wM"
bot = telebot.TeleBot(BOT_TOKEN)

eco_tips = [
    "♻️ Сдавай пластик, стекло и бумагу в переработку.",
    "💡 Выключай свет, когда уходишь из комнаты.",
    "🚴‍♂️ Пользуйся велосипедом или общественным транспортом.",
    "🌱 Посади растение — это улучшает качество воздуха.",
    "💧 Экономь воду — закрывай кран при чистке зубов.",
    "🛍 Используй многоразовые сумки."
]

# 🖼 Факты + картинки
eco_facts = [
    {
        "text": "🌍 Каждую минуту в мире покупают около 1 000 000 пластиковых бутылок.",
        "img": "images/bottles.jpg"
    },
    {
        "text": "🌲 Ежегодно исчезает около 10 миллионов гектаров лесов.",
        "img": "images/forest_loss.jpg"
    },
    {
        "text": "🐢 Более 100 000 морских животных умирают ежегодно из-за пластикового мусора.",
        "img": "images/turtle.jpg"
    },
    {
        "text": "🔋 Одна выброшенная батарейка может загрязнить до 20 м² земли тяжёлыми металлами.",
        "img": "images/battery.jpg"
    },
    {
        "text": "💨 В среднем автомобиль выделяет 120–150 г CO₂ на каждый километр пути.",
        "img": "images/co2.jpg"
    },
    {
        "text": "🌡 Последние 8 лет стали самыми жаркими в истории наблюдений.",
        "img": "images/hot_years.jpg"
    },
    {
        "text": "♻️ Только 9% всего произведённого пластика перерабатывается.",
        "img": "images/plastic.jpg"
    },
    {
        "text": "🐝 75% сельскохозяйственных культур зависят от опылителей, таких как пчёлы.",
        "img": "images/bees.jpg"
    }
]

eco_images = [
    "images/forest.jpg",
    "images/recycle.png",
    "images/earth.jpg"
]

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет! Я эко-бот 🌿\n"
        "Команды:\n"
        "/tip — эко-совет\n"
        "/image — случайная картинка\n"
        "/fact — факт с картинкой\n"
        "/help — список команд"
    )

@bot.message_handler(commands=['help'])
def help_cmd(message):
    bot.send_message(
        message.chat.id,
        "📘 Команды:\n"
        "/tip — эко-совет\n"
        "/image — случайная картинка\n"
        "/fact — факт с изображением\n"
        "/help — помощь"
    )

@bot.message_handler(commands=['tip'])
def give_tip(message):
    bot.send_message(message.chat.id, random.choice(eco_tips))

@bot.message_handler(commands=['image'])
def send_image(message):
    path = random.choice(eco_images)
    with open(path, "rb") as img:
        bot.send_photo(message.chat.id, img)

@bot.message_handler(commands=['fact'])
def send_fact(message):
    fact = random.choice(eco_facts)
    with open(fact["img"], "rb") as img:
        bot.send_photo(message.chat.id, img, caption=fact["text"])

@bot.message_handler(content_types=['text'])
def reply_text(message):
    bot.send_message(message.chat.id, "Напиши /help, чтобы увидеть все команды 🌿")

print("Бот запущен...")
bot.infinity_polling()

