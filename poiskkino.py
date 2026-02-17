import requests
import config


def config_request(part_request="", version="v1.3", params=None):
    headers = {
        'accept': "application/json",
        'X-API-KEY': config.API_TOKEN
    }

    url = f"{config.BASE_URL}/{version}/movie"
    if part_request:
        url += f"/{part_request}"

    response = requests.get(url, headers=headers, params=params)

    if response.status_code == 200:
        return response.json()
    else:
        return {'error': f'Error: {response.status_code} — {response.text}'}


def print_film(movie):
    title = movie.get('name', 'Неизвестно')
    year = movie.get('year', 'Неизвестно')
    description = movie.get('description', 'Описание отсутствует')

    raw_rating = movie.get('rating', 'Нет рейтинга')
    if isinstance(raw_rating, dict):
        rating = raw_rating.get('kp', 'Нет рейтинга')
    else:
        rating = raw_rating

    raw_poster = movie.get('poster', '')
    if isinstance(raw_poster, dict):
        poster_url = raw_poster.get('url', '')
    elif isinstance(raw_poster, str):
        poster_url = raw_poster
    else:
        poster_url = ''

    message = (
        f"🎬 {title} ({year})\n"
        f"⭐️ Рейтинг: {rating}\n"
        f"📜 Полное описание: {description}\n"
    )

    if poster_url:
        message += f"\n![Постер]({poster_url})"

    return message