import telebot
from flask import Flask
import threading
import os

# بياناتك الخاصة
API_TOKEN = '8498362319:AAHEiMFiwn48Nfqhau8rG5Y3ajXS8E-PMqw'
GROUP_ID = -1003774338583

bot = telebot.TeleBot(API_TOKEN)
app = Flask(__name__)

@app.route('/')
def index():
    return "Bot is running!"

def run_flask():
    # Render يحتاج منفذ (Port) محدد للعمل
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)

@bot.message_handler(func=lambda message: True)
def forward_to_group(message):
    try:
        # تنسيق الرسالة لتظهر بشكل مرتب في مجموعتك
        formatted_text = f"📦 **إشعار جديد:**\n\n{message.text}"
        bot.send_message(GROUP_ID, formatted_text, parse_mode='Markdown')
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # تشغيل خيط لـ Flask وخيط للبوت معاً
    threading.Thread(target=run_flask).start()
    bot.polling(none_stop=True)
