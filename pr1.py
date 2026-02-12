import requests
API_KEY = "589ec8557641f725efbf0acebac6a40d"
city = "Moscow"
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=ru"

try:
    response = requests.get(url)
    response.raise_for_status()  # проверка на ошибку СПАСИБО ДЖИПИТИ<3
    
    data = response.json()
    
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    wind_speed = data["wind"]["speed"]
    description = data["weather"][0]["description"]
    
    print(f"Температура: {temp}°C")
    print(f"Ощущается как: {feels_like}°C")
    print(f"Влажность: {humidity}%")
    print(f"Скорость ветра: {wind_speed} м/с")
    print(f"Описание: {description}")

except requests.exceptions.RequestException:
    print("Ошибка подключения к интернету или API.")
except KeyError:
    print("Ошибка обработки данных.")