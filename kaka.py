import telebot
import sqlite3

bot = telebot.TeleBot('')

conn = sqlite3.connect('data.db')
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    poop_count INTEGER DEFAULT 0
)
''')
conn.commit()
conn.close()

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Начни какать в рот хэшу /profile твой профиль, /kakat чтобы какать")

@bot.message_handler(commands=['kakat'])
def kakat(message):
    user_id = message.from_user.id
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()

    cursor.execute("SELECT poop_count FROM users WHERE user_id=?", (user_id,))
    result = cursor.fetchone()

    if result is None:
        cursor.execute("INSERT INTO users (user_id, poop_count) VALUES (?, ?)", (user_id, 1))
        conn.commit()
        bot.send_message(message.chat.id, "Ты покакал первый раз в рот хэшу")
    else:
        poop_count = result[0] + 1
        cursor.execute("UPDATE users SET poop_count=? WHERE user_id=?", (poop_count, user_id))
        conn.commit()
        bot.send_message(message.chat.id, f"Ты покакал в рот хэшу Всего раз: {poop_count}")

    conn.close()

@bot.message_handler(commands=['profile'])
def profile(message):
    user_id = message.from_user.id
    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()

    cursor.execute("SELECT poop_count FROM users WHERE user_id=?", (user_id,))
    result = cursor.fetchone()

    if result is None:
        bot.send_message(message.chat.id, "Ты ещё не покакал")
    else:
        bot.send_message(message.chat.id, f"Ты покакал уже {result[0]} раз")

    conn.close()
@bot.message_handler(commands=['hui'])
def linux(message):
	bot.send_message(message.chat.id, "Ты покакал в рот андролинуксу")
	
bot.polling()