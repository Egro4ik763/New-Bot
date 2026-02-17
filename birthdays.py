# birthdays.py (опционально)
from datetime import date
import json
import os

BIRTHDAYS_FILE = "birthdays.json"


def load_birthdays():
    """Загрузить дни рождения из файла"""
    if os.path.exists(BIRTHDAYS_FILE):
        with open(BIRTHDAYS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}


def save_birthdays(birthdays_data):
    """Сохранить дни рождения в файл"""
    with open(BIRTHDAYS_FILE, 'w', encoding='utf-8') as f:
        json.dump(birthdays_data, f, ensure_ascii=False, indent=2)


def add_birthday(user_id, name, day, month):
    """Добавить день рождения"""
    birthdays = load_birthdays()

    if str(user_id) not in birthdays:
        birthdays[str(user_id)] = []

    birthdays[str(user_id)].append({
        "name": name,
        "day": day,
        "month": month
    })

    save_birthdays(birthdays)
    return True


def get_user_birthdays(user_id):
    """Получить дни рождения пользователя"""
    birthdays = load_birthdays()
    return birthdays.get(str(user_id), [])