import requests


def get_weather(city, params):
    url = f"https://wttr.in/{city}"
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return f"Погода в {city}: {response.text.strip()}"
    else:
        return f"Ошибка при получении погоды ({response.status_code})"


def main():
    city = "London"
    params = {
        '': 'nTqu',
        'lang': 'en'
    }
    print(get_weather(city, params))
    print(get_weather("svo", params))
    print(get_weather("Череповц", params={'': 'nTqmM', 'lang': 'ru'}))


if __name__ == "__main__":
    main()
