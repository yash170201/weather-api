from dotenv import load_dotenv
from pprint import pprint
import requests
import os
from datetime import datetime, timedelta
from suggest_outfit import suggest_outfit
from advice import get_advice
from ai_message import generate_ai_message
from ai_engine import generate_ai_insights
from bag_pack import generate_packing_list

load_dotenv()

def get_weather_and_outfit(city, target_date,category="all"):
    url = f"https://api.openweathermap.org/data/2.5/forecast?appid={os.getenv('API_KEY')}&q={city},IN&units=metric"

    weather_data = requests.get(url).json()
    # pprint(weather_data)

    today = datetime.today().date()
    target = datetime.strptime(target_date, "%Y-%m-%d").date()
    if target > today + timedelta(days=5):
        return {"error": "Date out of forecast range (max 5 days)"}

    temps = []
    weather_types = []
    icons = []
    
    for item in weather_data["list"]:
        forecast_date = item["dt_txt"].split(" ")[0]

        if forecast_date == target_date:
            temps.append(item["main"]["temp"])
            weather_types.append(item["weather"][0]["main"])
            icons.append(item["weather"][0]["icon"])

    if not temps:
        return {"error": "No data found for this date"}

    avg_temp = sum(temps) / len(temps)
    weather_main = max(set(weather_types), key=weather_types.count)

    outfit,products = suggest_outfit(avg_temp, weather_main,category)
    icon = max(set(icons), key=icons.count)
    tone, insights = generate_ai_insights(avg_temp, weather_main)
    packing_list = generate_packing_list(avg_temp, weather_main)

    
    return {
        "city": city,
        "date": target_date,
        "avg_temp": round(avg_temp, 2),
        "weather": weather_main,
        "outfit": outfit,
        "advice": get_advice(avg_temp, weather_main),
         "icon": icon,
         "products": products,
         "ai_message": generate_ai_message(avg_temp, weather_main),
         "tone": tone,
"insights": insights,
"category": category,
"packing_list": packing_list
    }

if __name__=="__main__":
    city = input("Enter city: ")
    date = input("Enter date (YYYY-MM-DD): ")

    result = get_weather_and_outfit(city, date)

    print("\n")
    pprint(result)

