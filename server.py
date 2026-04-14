from flask import Flask,render_template,request
from weather import get_weather_and_outfit
from waitress import serve

app = Flask(__name__)
@app.route('/')
@app.route('/index')
def index():
    return render_template("index.html")

@app.route('/weather', methods=["POST"])
def get_weather():
    city = request.form.get('city')
    date = request.form.get('date')
    category = request.form.get("category", "all")
    print(city)
    print(date)

    if not city or not city.strip():
        city = "Indore"

    if not date:
        return render_template("city_not_found.html", message="Please select a date")

    result = get_weather_and_outfit(city, date,category)

    if "error" in result:
        return render_template("city_not_found.html", message=result["error"])
    icon=result.get("icon", "")
    print(result)

    bg_class = "default"

    if "Clear" in result["weather"]:
        bg_class = "sunny"
    elif "Rain" in result["weather"]:
        bg_class = "rainy"
    elif "Cloud" in result["weather"]:
        bg_class = "cloudy"

    return render_template(
        "weather.html",
        city=result["city"],
        date=result["date"],
        temp=result["avg_temp"],
        weather=result["weather"],
        outfit=result["outfit"],
        advice = result["advice"],
        icon=icon,
        products=result["products"],
        ai_message =result["ai_message"],
        bg_class=bg_class,
        tone=result["tone"],
insights=result["insights"],
category = result["category"],
 packing_list=result["packing_list"]
    )

if __name__ == "__main__":
    serve(app,host="0.0.0.0", port = "8000")
