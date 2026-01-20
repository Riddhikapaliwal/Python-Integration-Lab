import requests

API_KEY= "fff30b044fcf39d6f8eacde7833adf4e"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
    response= requests.get(url)
    data= response.json()

    if data["cod"] != 200:
        print("city not found!!")
        return

    main= data["main"]
    weather= data["weather"][0]

    print(f"Weather in {city}:")
    print(f"Temperature: {main['temp']}^C")
    print(f"Humidity: {main['humidity']}%")
    print(f"Condition: {weather['description']}")

if __name__=="__main__":
    city=input("Enter the city: ")
    get_weather(city)
