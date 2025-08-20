from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import requests

TOKEN = "BOT-TOKEN"
NEWS_API_KEY = "API TOKEN"

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🌍 Главные новости", callback_data="top")],
        [InlineKeyboardButton("💻 Технологии", callback_data="technology")],
        [InlineKeyboardButton("🎬 Развлечения", callback_data="entertainment")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("Выберите категорию новостей:", reply_markup=reply_markup)

# Получение новостей с NewsAPI
def get_news(category):
    url = f"https://newsapi.org/v2/top-headlines?country=us&category={category}&apiKey={NEWS_API_KEY}"
    response = requests.get(url).json()
    articles = response.get("articles", [])
    news_list = []
    for article in articles[:5]:  # берем только первые 5 новостей
        news_list.append(f"📰 {article['title']}\n{article['url']}")
    return "\n\n".join(news_list) if news_list else "Новости не найдены."

# Обработка кнопок
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    category = query.data
    news = get_news(category)
    await query.edit_message_text(news)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()

if __name__ == "__main__":
    main()
