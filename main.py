import time
import operator
from datetime import datetime

from pyrogram import Client, filters
from pyrogram.types import Message, CallbackQuery, InputMediaPhoto

import config
import buttons
import keyboards
import reminders
from custom_filters import button_filter, inline_button_filter
from poiskkino import config_request, print_film
from random_cat import get_random_cat

bot = Client(
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
    name="my_cool_bot",
)


# Основные команды
@bot.on_message(filters=filters.command("start"))
async def start_command(client: Client, message: Message):
    await message.reply(
        "👋 Добро пожаловать! Я многофункциональный бот.\n"
        "Используйте кнопки ниже для навигации:",
        reply_markup=keyboards.main_keyboard
    )


@bot.on_message(filters=filters.command("help") | button_filter(buttons.help_button))
async def help_command(client: Client, message: Message):
    await message.reply(
        "🆘 Доступные команды:\n\n"
        "/start - Запустить бота\n"
        "/time - Текущее время\n"
        "/help - Это сообщение\n"
        "/reminders - Напоминания и обратный отсчёт\n"
        "/birthday - Дни рождения\n"
        "/countdown - Обратный отсчёт\n"
        "/cat - Случайный котик\n"
        "/film - Поиск фильма\n\n"
        "Также используйте кнопки меню для навигации!",
        reply_markup=keyboards.main_keyboard
    )


@bot.on_message(filters=filters.command("time") | button_filter(buttons.time_button))
async def time_command(client: Client, message: Message):
    current_time = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    await message.reply(
        f"🕐 Текущее время: {current_time}",
        reply_markup=keyboards.main_keyboard
    )


# Кнопка "Назад"
@bot.on_message(button_filter(buttons.back_button))
async def back_command(client: Client, message: Message):
    await message.reply(
        "🔙 Возвращаемся в главное меню:",
        reply_markup=keyboards.main_keyboard
    )


# Настройки
@bot.on_message(filters=filters.command("settings") | button_filter(buttons.settings_button))
async def settings_command(client: Client, message: Message):
    await message.reply(
        "⚙️ Настройки\n\n"
        "Выберите опцию:",
        reply_markup=keyboards.settings_keyboard
    )


# Котики
@bot.on_message(filters=filters.command("cat") | button_filter(buttons.cats_button))
async def cat_command(client: Client, message: Message):
    try:
        cat_url = get_random_cat()
        await message.reply_photo(
            photo=cat_url,
            caption="🐱 Вот вам котик!",
            reply_markup=keyboards.cats_inline_keyboard
        )
    except Exception as e:
        await message.reply(
            "😿 Не удалось получить котика. Попробуйте позже.",
            reply_markup=keyboards.main_keyboard
        )


@bot.on_callback_query(inline_button_filter(buttons.cat_random_inline_button))
async def cat_callback(client: Client, callback_query: CallbackQuery):
    try:
        cat_url = get_random_cat()
        await callback_query.message.edit_media(
            media=InputMediaPhoto(
                media=cat_url,
                caption="🐱 А вот и новый котик!"
            ),
            reply_markup=keyboards.cats_inline_keyboard
        )
    except Exception as e:
        await callback_query.message.reply(
            "😿 Не удалось получить нового котика.",
            reply_markup=keyboards.main_keyboard
        )
    await callback_query.answer()


# Напоминания
@bot.on_message(filters=filters.command("reminders") | button_filter(buttons.reminders_button))
async def reminders_command(client: Client, message: Message):
    await message.reply(
        "📅 Напоминания\n\n"
        "Выберите опцию:",
        reply_markup=keyboards.reminders_keyboard
    )


# Обратный отсчёт (до лета и нового года)
@bot.on_message(filters=filters.command("countdown") | button_filter(buttons.countdown_button))
async def countdown_command(client: Client, message: Message):
    # Получаем все напоминания
    reminders_text = reminders.get_reminders()

    await message.reply(
        f"⏳ Обратный отсчёт:\n\n{reminders_text}",
        reply_markup=keyboards.reminders_keyboard
    )


# Дни рождения
@bot.on_message(filters=filters.command("birthday") | button_filter(buttons.birthday_button))
async def birthday_command(client: Client, message: Message):
    # Если команда с параметрами
    if message.text and len(message.text.split()) == 3 and message.text.startswith('/birthday'):
        parts = message.text.split()
        try:
            day = int(parts[1])
            month = int(parts[2])

            if 1 <= month <= 12 and 1 <= day <= 31:
                countdown = reminders.get_birthday_countdown(day, month)
                if countdown:
                    await message.reply(
                        f"{countdown}",
                        reply_markup=keyboards.reminders_keyboard
                    )
                else:
                    await message.reply(
                        "❌ Неверная дата дня рождения.",
                        reply_markup=keyboards.reminders_keyboard
                    )
            else:
                await message.reply(
                    "❌ Неверный формат даты. Используйте: /birthday ДЕНЬ МЕСЯЦ\nПример: /birthday 15 8",
                    reply_markup=keyboards.reminders_keyboard
                )
        except ValueError:
            await message.reply(
                "❌ Неверный формат. Используйте: /birthday ДЕНЬ МЕСЯЦ\nПример: /birthday 15 8",
                reply_markup=keyboards.reminders_keyboard
            )
    else:
        # Показываем примеры дней рождений
        examples_text = "🎂 Примеры дней рождений:\n\n"
        for name, day, month in reminders.EXAMPLE_BIRTHDAYS:
            countdown = reminders.get_birthday_countdown(day, month)
            examples_text += f"• {name} ({day:02d}.{month:02d}): {countdown}\n\n"

        examples_text += "\nЧтобы проверить свою дату, используйте:\n/birthday ДЕНЬ МЕСЯЦ\nНапример: /birthday 15 8"

        await message.reply(
            examples_text,
            reply_markup=keyboards.reminders_keyboard
        )


# Добавление дня рождения
@bot.on_message(filters=filters.command("addbirthday"))
async def add_birthday_command(client: Client, message: Message):
    """Добавить день рождения"""
    if len(message.command) == 4:
        try:
            name = message.command[1]
            day = int(message.command[2])
            month = int(message.command[3])

            if 1 <= month <= 12 and 1 <= day <= 31:
                countdown = reminders.get_birthday_countdown(day, month)
                await message.reply(
                    f"✅ День рождения для '{name}' добавлен в список примеров!\n"
                    f"📅 Дата: {day:02d}.{month:02d}\n\n"
                    f"{countdown}\n\n"
                    f"⚠️ Это демо-версия. Для постоянного хранения birthdays.py нужно доработать.",
                    reply_markup=keyboards.reminders_keyboard
                )
            else:
                await message.reply(
                    "❌ Неверная дата.",
                    reply_markup=keyboards.reminders_keyboard
                )
        except ValueError:
            await message.reply(
                "❌ Неверный формат. Используйте: /addbirthday ИМЯ ДЕНЬ МЕСЯЦ\nПример: /addbirthday Мама 15 8",
                reply_markup=keyboards.reminders_keyboard
            )
    else:
        await message.reply(
            "📝 Добавить день рождения:\n"
            "/addbirthday ИМЯ ДЕНЬ МЕСЯЦ\n\n"
            "Пример:\n"
            "/addbirthday Мама 15 8\n"
            "/addbirthday Папа 10 3\n\n"
            "⚠️ Эта команда добавляет дни рождения только в демо-список.",
            reply_markup=keyboards.reminders_keyboard
        )


# Мои дни рождения
@bot.on_message(filters=filters.command("mybirthdays"))
async def my_birthdays_command(client: Client, message: Message):
    """Показать мои дни рождения"""
    user_birthdays = reminders.EXAMPLE_BIRTHDAYS

    if not user_birthdays:
        await message.reply(
            "📝 У меня пока нет сохранённых дней рождений. Добавьте их командой /addbirthday",
            reply_markup=keyboards.reminders_keyboard
        )
        return

    text = "🎂 Примеры дней рождений (демо):\n\n"
    for name, day, month in user_birthdays[:10]:
        countdown = reminders.get_birthday_countdown(day, month)
        text += f"• {name} ({day:02d}.{month:02d}): {countdown}\n\n"

    text += "\nДля постоянного хранения нужно подключить birthdays.py"
    await message.reply(text, reply_markup=keyboards.reminders_keyboard)


# Поиск фильмов
@bot.on_message(filters=filters.command("film") | button_filter(buttons.search_films))
async def search_film_command(client: Client, message: Message):
    await message.reply(
        "🎬 Введите название фильма для поиска:",
        reply_markup=keyboards.main_keyboard
    )


# Случайный фильм
@bot.on_message(button_filter(buttons.random_films))
async def random_film_command(client: Client, message: Message):
    await message.reply(
        "🍿 Случайный фильм (функция в разработке)",
        reply_markup=keyboards.settings_keyboard
    )


# Обработка текстовых сообщений
@bot.on_message(filters.text & ~filters.command(
    ["start", "help", "time", "settings", "cat", "reminders", "birthday", "countdown", "addbirthday", "mybirthdays",
     "film"]))
async def echo(client: Client, message: Message):
    text = message.text.lower()

    # Автоматическое определение ключевых слов
    if "день рождения" in text or "др" in text:
        await birthday_command(client, message)
    elif "новый год" in text or "нг" in text:
        countdown_text = reminders.get_reminders().split('\n')[1]  # Берём только Новый год
        await message.reply(
            f"🎄 {countdown_text}",
            reply_markup=keyboards.reminders_keyboard
        )
    elif "лето" in text:
        countdown_text = reminders.get_reminders().split('\n')[0]  # Берём только лето
        await message.reply(
            f"☀️ {countdown_text}",
            reply_markup=keyboards.reminders_keyboard
        )
    elif "котик" in text or "кот" in text or "кошка" in text:
        await cat_command(client, message)
    elif "фильм" in text or "кино" in text:
        await search_film_command(client, message)
    else:
        await message.reply(
            f"Вы написали: {message.text}\n\n"
            f"Используйте кнопки меню или команды для навигации.",
            reply_markup=keyboards.main_keyboard
        )


if __name__ == "__main__":
    print("Бот запущен...")
    bot.run()