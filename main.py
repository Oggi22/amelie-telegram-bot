import os
import openai
from flask import Flask, request
from telegram import Bot, Update
from telegram.ext import Dispatcher, CommandHandler, MessageHandler, filters

app = Flask(_name_)
bot = Bot(token=os.environ["TelegramBotToken"])
dispatcher = Dispatcher(bot, None, workers=0, use_context=True)
openai.api_key = os.environ["OpenaiKey"]

def start(update, context):
    update.message.reply_text("Hallo, ich bin Amelie, dein KI-Begleiter bei Liebeskummer. Schreib mir einfach, was dich bewegt.")

def handle_message(update, context):
    user_message = update.message.text
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": user_message}]
    )
    reply = response.choices[0].message.content
    update.message.reply_text(reply)
dispatcher.add_handler(CommandHandler("start", start))
dispatcher.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

@app.route(f"/{os.environ['TelegramBotToken']}", methods=["POST"])
def webhook():
    update = Update.de_json(request.get_json(force=True), bot)
    dispatcher.process_update(update)
    return "ok"

@app.route("/")
def index():
    return "Bot läuft."

if _name_ == "_main_":
    app.run(host="0.0.0.0", port=5000)
