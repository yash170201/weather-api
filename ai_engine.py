def generate_ai_insights(temp, weather):
    insights = []
    tone = ""

    # 🌡 Temperature logic
    if temp > 35:
        tone = "🔥 It's quite hot!"
        insights.append("Wear light, breathable cotton clothes.")
        insights.append("Avoid direct sunlight during peak hours.")
        insights.append("Stay hydrated throughout the day.")

    elif temp < 15:
        tone = "🥶 It's cold outside!"
        insights.append("Layer your clothing to retain body heat.")
        insights.append("Carry a jacket or sweater.")

    else:
        tone = "😊 Weather looks comfortable."
        insights.append("You can go with casual and comfortable outfits.")

    # 🌧 Weather logic
    if "rain" in weather.lower():
        insights.append("Carry an umbrella or raincoat.")
        insights.append("Wear waterproof footwear.")

    elif "cloud" in weather.lower():
        insights.append("Light layers are recommended due to cloudy conditions.")

    elif "clear" in weather.lower():
        insights.append("Perfect weather for outdoor activities.")
        insights.append("Consider sunglasses and sunscreen.")

    return tone, insights