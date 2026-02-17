# buttons.py (дополнить существующий код)
from pyrogram.types import KeyboardButton, InlineKeyboardButton
from pyrogram import emoji

back_button = KeyboardButton(f"{emoji.BACK_ARROW}Назад")

time_button = KeyboardButton(f"{emoji.ALARM_CLOCK}Время")
help_button = KeyboardButton(f"{emoji.WHITE_QUESTION_MARK}Помощь")
settings_button = KeyboardButton(f"{emoji.GEAR}Настройки")

search_films= KeyboardButton(f"{emoji.FILM_FRAMES}Поиск фильма")
random_films= KeyboardButton(f"{emoji.FILM_PROJECTOR}Рандомный фильм")

cats_button = KeyboardButton(f"{emoji.CAT}Кошары туть")

# Новые кнопки для напоминаний
reminders_button = KeyboardButton(f"{emoji.CALENDAR}Напоминания")
birthday_button = KeyboardButton(f"{emoji.BIRTHDAY_CAKE}День рождения")
countdown_button = KeyboardButton(f"{emoji.HOURGLASS_DONE}Обратный отсчёт")

cat_random_inline_button = InlineKeyboardButton(f"{emoji.CAT_WITH_WRY_SMILE}Другой кощак туть", callback_data="cats_button")