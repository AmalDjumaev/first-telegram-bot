from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

TOKEN = "8205595488:AAHadARgJH9a3FZZ5XK9MfjIerPQrr5B-VM"

# Кнопки (клавиатура)
keyboard = [
    ["Меню", "Доставка"],
    ["Контакты", "Выход "]
]

markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# Старт
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Выбери кнопку 👇",
        reply_markup=markup
    )

# Ответ на нажатие кнопок
async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "Меню":
        await update.message.reply_photo(
    "https://www.afisha.uz/uploads/media/2025/06/612e7778018af9edcaa557d420d3b793.png",
    caption="Вот меню 🍽️"
)

    elif text == "Доставка":
        await update.message.reply_text("Доставка до дома и самовывоз")
    elif text == "Контакты":
        await update.message.reply_text("+777777777")
    elif text == "Выход ":
        await update.message.reply_text("Ждем вас снова ")
    else:
        await update.message.reply_text("Нажми кнопку ниже 👇", reply_markup=markup)

# Подключение обработчиков
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))
# Запуск
app.run_polling()
