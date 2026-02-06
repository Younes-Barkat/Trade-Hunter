import os
import logging
from typing import Final
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from telegram.request import HTTPXRequest
import google.generativeai as genai

load_dotenv()

BOT_USERNAME: Final = os.getenv('BOT_USERNAME')
TELEGRAM_TOKEN: Final = os.getenv('TELEGRAM_TOKEN')
GOOGLE_API_KEY: Final = os.getenv('GEMINI_API_KEY')


genai.configure(api_key=GOOGLE_API_KEY)


logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)




def trade_signal(message_text: str) -> str:


    prompt = f"""
extract crypto trading information from this message.

Return only this format (plain text, no bolding, no markdown, no intro, no outro):


Coin: [coin/symbol]
Type: [LONG/SHORT]
Leverage: [amount]

Entry: [price]

Targets:
Target 1: [price]
Target 2: [price]
Target 3: [price]
(add more if available)

Stop Loss: [price or percentage]

if some infos is missing, write "no info".
  
if he message is not a crypto trading signal (for example  it's something like a normal message random text or a news article ....)
reply only with the exact word: could not find a signal
 
Message to analyze:
{message_text}
"""

    try:
        model = genai.GenerativeModel('gemini-2.5-flash-lite')
        response = model.generate_content(prompt)

        if response and response.text:
            cleaned = response.text.strip().replace('**', '').replace('*', '')
            return cleaned

        return "Gemini returned an empty response."

    except Exception as e:
        logger.error(f"Gemini API error: {e}")
        return f"Error: {str(e)}"


async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):

    welcome = """
Welcome to Trade Hunter Bot
i organize messy crypto trading signals into clean, formatted messages.

How to use:
-paste or forward any trading signal
-i will extract: coin, entry, targets, stop loss, leverage
-i will give you back a well formatted signal

Creator Github: https://github.com/Younes-Barkat
try to send me a signal now!!!!! 
"""
    await update.message.reply_text(welcome)


async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = """
 Help:
Just send me any crypto trading signal message.

Example:
BTC/USDT SHORT
Entry 100.000
Targets: 98.990, 98.000, 97.543
Stop: 5-10%
Leverage: 20x

i will format it nicely for you
"""
    await update.message.reply_text(help_text)


async def handle_msg(update: Update, context: ContextTypes.DEFAULT_TYPE):


    if not update.message or not update.message.text:
        return

    message_text = update.message.text
    logger.info(f"Processing message: {message_text[:50]}...")

    processing_msg = await update.message.reply_text("Analyzing signal...")

    try:
        formatted_signal = trade_signal(message_text)

        await processing_msg.delete()

        await update.message.reply_text(formatted_signal)
        logger.info("Signal processed successfully")

    except Exception as e:
        logger.error(f"Handler error: {e}")

        try:
            await processing_msg.delete()
        except:
            pass

        await update.message.reply_text(
            "Something went wrong. Please try again."
        )


async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logger.error(f"Update {update} caused error: {context.error}")



def main():

    print("Starting Trade Hunter Bot...")

    try:
        model = genai.GenerativeModel('gemini-2.5-flash-lite')
        test = model.generate_content('Say "API working"')
        print(f"Gemini API: {test.text.strip()}")
    except Exception as e:
        print(f"Gemini test failed: {e}")
        return

    request = HTTPXRequest()

    app = Application.builder() \
        .token(TELEGRAM_TOKEN) \
        .request(request) \
        .build()

    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_msg))
    app.add_error_handler(error_handler)


    print("bot is online and running....")



    app.run_polling(
        allowed_updates=Update.ALL_TYPES,
        drop_pending_updates=True
    )


if __name__ == '__main__':
    main()