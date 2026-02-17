# keyboards.py (обновить)
from pyrogram.types import ReplyKeyboardMarkup, InlineKeyboardMarkup
import buttons

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [buttons.time_button, buttons.help_button, buttons.search_films],
        [buttons.settings_button, buttons.cats_button, buttons.reminders_button]
    ],
    resize_keyboard=True
)

settings_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [buttons.back_button, buttons.random_films],
    ],
    resize_keyboard=True
)

# Новая клавиатура для напоминаний
reminders_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [buttons.birthday_button, buttons.countdown_button],
        [buttons.back_button]
    ],
    resize_keyboard=True
)

cats_inline_keyboard = InlineKeyboardMarkup(
    [
        [buttons.cat_random_inline_button]
    ],
)