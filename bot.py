from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8648827769:AAHVCdaFgE7sVWpdEwx6x-_KjYPZeh969jQ"

USER_1 = 8504860947
USER_2 = 6724309398

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Bot attivo")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text
    user = update.message.from_user.id

    await context.bot.send_message(chat_id=USER_1, text=f"{user}: {msg}")
    await context.bot.send_message(chat_id=USER_2, text=f"{user}: {msg}")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

app.run_polling()