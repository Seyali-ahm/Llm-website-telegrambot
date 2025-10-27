# Simple in-memory storage for user data
# Could be replaced with a database for persistence
user_data = {}

def init_user(user_id: int):
    if user_id not in user_data:
        user_data[user_id] = {"chat_history": [], "website_content": ""}

def set_website_content(user_id: int, content: str):
    init_user(user_id)
    user_data[user_id]["website_content"] = content

def add_user_message(user_id: int, message: str):
    init_user(user_id)
    user_data[user_id]["chat_history"].append({"role": "user", "content": message})

def add_bot_reply(user_id: int, message: str):
    init_user(user_id)
    user_data[user_id]["chat_history"].append({"role": "assistant", "content": message})

def get_user_history(user_id: int):
    init_user(user_id)
    return user_data[user_id]["chat_history"]

def get_website_content(user_id: int):
    init_user(user_id)
    return user_data[user_id]["website_content"]
