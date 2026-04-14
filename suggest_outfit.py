from products import PRODUCTS

def suggest_outfit(temp, weather,category="all"):
    outfit = []
    products = []
    base_products = [] 

    # 🌡 Temperature logic
    if temp > 35:
        outfit += ["Light cotton T-shirt", "Shorts"]
        base_products += PRODUCTS["hot"]

    elif temp < 15:
        outfit += ["Jacket", "Sweater"]
        base_products += PRODUCTS["cold"]

    else:
        outfit += ["Shirt", "Jeans"]
        base_products += PRODUCTS["hot"][:1]  # light option

    # 🌧 Weather logic
    if "rain" in weather.lower():
        outfit += ["Umbrella"]
        base_products += PRODUCTS["rain"]

    if "clear" in weather.lower():
        outfit += ["Sunglasses"]
        base_products += PRODUCTS["clear"]

    if category == "all":
        products = base_products
    else:
        products = [p for p in base_products if p.get("category") == category]

    #fallback
    if not products:
        products = [{
            "name": "No matching items",
            "img": "https://via.placeholder.com/150",
            "link": "#"
        }]

    return outfit, products