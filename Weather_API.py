import requests
from dotenv import load_dotenv
import os
import json


import anthropic

load_dotenv()
#print (f"API_KEY: {os.getenv('WEATHER_API_KEY')}" )

def get_weather(city):

    request_url = f"https://api.openweathermap.org/data/2.5/weather?appid={os.getenv("WEATHER_API_KEY")}&q={city}&units=metric"

    weather = requests.get(request_url).json()
    #print(json.dumps(weather, indent=4))

    print (f"\n**** Temperature in {weather["name"]} ****")
    print(weather["main"]["temp"])

if __name__ == "__main__":
    get_weather("London")
    get_weather("Bern")