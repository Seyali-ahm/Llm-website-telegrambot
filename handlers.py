from telegram import Update
from telegram.ext import ContextTypes
from scraper import scrape_website
from groq_client import ask_groq
from user_data import add_user_message, add_bot_reply, set_website_content, get_user_history, get_website_content

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    await update.message.reply_text(
        "Hi! I am your AI assistant 🤖.\n"
        "Please send me the URL of the website you want me to answer questions about."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    text = update.message.text

    # If user has not provided website content, treat message as URL
    if not get_website_content(user_id):
        website_text = scrape_website(text)
        set_website_content(user_id, website_text)
        await update.message.reply_text(
            "Website content fetched! Now you can ask me questions about this website."
        )
        return

    # Add user message
    add_user_message(user_id, text)

    # Build prompt for Groq
    system_message = {
        "role": "system",
        "content": f"You are an AI assistant. Answer questions based on the following website content only:\n{get_website_content(user_id)}"
    }
    messages = [system_message] + get_user_history(user_id)

    # Get response from Groq
    bot_reply = ask_groq(messages)
    add_bot_reply(user_id, bot_reply)

    await update.message.reply_text(bot_reply)
