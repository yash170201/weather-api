def get_advice(temp, weather):
    if temp > 35:
        return "Stay hydrated and avoid direct sunlight"
    elif temp < 15:
        return "Wear warm clothes to stay comfortable"
    elif "rain" in weather.lower():
        return "Carry an umbrella"
    return "Weather looks comfortable"