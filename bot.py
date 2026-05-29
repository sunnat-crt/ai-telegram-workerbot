from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
from openai import OpenAI

TOKEN = "8880471796:AAEtWFaclZlCOibaEZo9SLThHOTfwANCo0c"
OPENAI_API_KEY = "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"

client = OpenAI(api_key=OPENAI_API_KEY)

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    response = client.responses.create(
        model="gpt-5",
        input=user_text
    )

    await update.message.reply_text(response.output_text)

app = Application.builder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, chat)
)

app.run_polling()
