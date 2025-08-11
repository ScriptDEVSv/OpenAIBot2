import os
import threading
import asyncio
import aiohttp
from telegram import Update
from telegram.ext import Updater, MessageHandler, Filters, CallbackContext

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
DATA_FILE = "fresh_data.txt"
API_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL_NAME = "openai/gpt-oss-20b:free"

def load_fresh_data():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "Свежих данных нет."

async def query_openrouter_async(messages):
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }
    json_data = {
        "model": MODEL_NAME,
        "messages": messages,
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(API_URL, headers=headers, json=json_data) as resp:
            if resp.status == 200:
                data = await resp.json()
                return data["choices"][0]["message"]["content"]
            else:
                text = await resp.text()
                print(f"OpenRouter API error {resp.status}: {text}")
                return "Ошибка при обработке запроса."

def run_async(coro):
    return asyncio.run(coro)

def handle_message(update: Update, context: CallbackContext):
    user_text = update.message.text
    fresh_data = load_fresh_data()
    messages = [
        {"role": "system", "content": f"Ты — бот с самыми свежими данными 2025 года:\n{fresh_data}"},
        {"role": "user", "content": user_text},
    ]
    answer = run_async(query_openrouter_async(messages))
    update.message.reply_text(answer)

def main():
    updater = Updater(token=TELEGRAM_TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))

    updater.start_polling()
    print("Бот запущен...")
    updater.idle()

if __name__ == "__main__":
    main()
