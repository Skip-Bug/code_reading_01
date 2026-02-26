import requests


def get_weather(city, params):
    url = f"https://wttr.in/{city}"
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.text


def main():
    cities_with_params = [
        ("London", {'': 'nTqu', 'lang': 'en'}),
        ("svo", {'': 'nTqu', 'lang': 'en'}),
        ("Череповец", {'': 'nTqmM', 'lang': 'ru'})
    ]

    for city, params in cities_with_params:
        weather_text = get_weather(city, params)
        print(f"Погода в {city}: {weather_text.strip()}")


if __name__ == "__main__":
    main()
