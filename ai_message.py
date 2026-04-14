def generate_ai_message(temp, weather):
    if temp > 35:
        return "It's quite hot! Light clothes and hydration are recommended."
    elif "rain" in weather.lower():
        return "Rain expected. Stay dry and carry essentials."
    return "Weather looks comfortable for outdoor activities."