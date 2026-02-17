# reminders.py
import datetime
import math


def get_days_until_next_birthday(birthday_date: datetime.date, current_date: datetime.date = None):
    """Calculate days until next birthday"""
    if current_date is None:
        current_date = datetime.date.today()

    # Create this year's birthday
    birthday_this_year = birthday_date.replace(year=current_date.year)

    # If birthday has passed this year, use next year's birthday
    if birthday_this_year < current_date:
        birthday_next = birthday_date.replace(year=current_date.year + 1)
    else:
        birthday_next = birthday_this_year

    return (birthday_next - current_date).days


def get_days_until_summer(current_date: datetime.date = None):
    """Calculate days until June 1st (start of summer)"""
    if current_date is None:
        current_date = datetime.date.today()

    current_year = current_date.year

    # Summer starts on June 1st
    summer_start = datetime.date(current_year, 6, 1)

    # If summer has passed this year, use next year
    if summer_start < current_date:
        summer_start = datetime.date(current_year + 1, 6, 1)

    return (summer_start - current_date).days


def get_days_until_new_year(current_date: datetime.date = None):
    """Calculate days until next New Year"""
    if current_date is None:
        current_date = datetime.date.today()

    current_year = current_date.year

    # New Year is January 1st
    new_year = datetime.date(current_year + 1, 1, 1)

    return (new_year - current_date).days


def get_reminders():
    """Get all reminders with formatted text"""
    today = datetime.date.today()

    reminders = []

    # Days until summer
    summer_days = get_days_until_summer(today)
    reminders.append(f"☀️ До лета: {summer_days} дней")

    # Days until New Year
    new_year_days = get_days_until_new_year(today)
    reminders.append(f"🎄 До Нового года: {new_year_days} дней")

    return "\n".join(reminders)


def get_birthday_countdown(birthday_day: int, birthday_month: int):
    """Get countdown for specific birthday"""
    today = datetime.date.today()

    try:
        birthday_date = datetime.date(today.year, birthday_month, birthday_day)
    except ValueError:
        # Handle February 29th for non-leap years
        if birthday_month == 2 and birthday_day == 29:
            birthday_date = datetime.date(today.year, 2, 28)
        else:
            return None

    days_left = get_days_until_next_birthday(birthday_date, today)

    if days_left == 0:
        return "🎉 Сегодня день рождения! Поздравляем! 🎂"
    elif days_left == 1:
        return "🎂 До дня рождения остался 1 день!"
    else:
        return f"🎂 До дня рождения осталось {days_left} дней"


# Example birthdays (you can add more or make this configurable)
EXAMPLE_BIRTHDAYS = [
    ("Мой день рождения", 15, 8),  # August 15
    ("Друг", 10, 3),  # March 10
    ("Подруга", 25, 12),  # December 25
]