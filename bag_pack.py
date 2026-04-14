def generate_packing_list(temp, weather):
    bag = {
        "clothing": [],
        "footwear": [],
        "accessories": [],
        "essentials": []
    }

    # 🌡 Temperature logic
    if temp > 35:
        bag["clothing"] += ["T-shirts", "Shorts"]
        bag["essentials"] += ["Sunscreen", "Water bottle"]

    elif temp < 15:
        bag["clothing"] += ["Jacket", "Sweater"]
        bag["essentials"] += ["Moisturizer"]

    else:
        bag["clothing"] += ["Shirts", "Jeans"]

    # 🌧 Weather logic
    if "rain" in weather.lower():
        bag["accessories"] += ["Umbrella"]
        bag["footwear"] += ["Waterproof shoes"]

    elif "clear" in weather.lower():
        bag["accessories"] += ["Sunglasses"]

    # 👟 default footwear
    if not bag["footwear"]:
        bag["footwear"] += ["Casual shoes"]

    return bag