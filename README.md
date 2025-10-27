# 🖥️ Website-Aware AI Telegram Bot

This is a **Telegram bot** powered by **Groq LLaMA (LLM)** that can answer questions based on any website you provide.

---

## Features

- Accepts a **website URL** from the user.
- Scrapes and processes the website content.
- Answers user questions using **Groq LLaMA** (LLM) **based only on the website content**.
- Supports **per-user chat memory**.
- Modular, clean Python code — ready for deployment.

---

## Tech Stack

- **Python 3.11+**
- **python-telegram-bot** → Telegram integration
- **python-dotenv** → Securely manage API keys
- **BeautifulSoup** → Website scraping
- **Groq API** → LLaMA 3.3-70b-versatile LLM

---

## Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/website-telegram-bot.git
cd website-telegram-bot
