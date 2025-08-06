def recommend_outfit(weather, occasion):
    outfit = ""

    # Weather-based suggestions
    if weather.lower() in ["sunny", "hot"]:
        outfit += "Light cotton shirt, shorts, sunglasses"
    elif weather.lower() in ["rainy", "wet"]:
        outfit += "Waterproof jacket, jeans, boots, umbrella"
    elif weather.lower() in ["cold", "chilly"]:
        outfit += "Sweater, coat, scarf, warm pants"
    else:
        outfit += "Casual wear"

    # Occasion-based suggestions
    if occasion.lower() == "formal":
        outfit += " + Blazer, dress shoes"
    elif occasion.lower() == "party":
        outfit += " + Stylish top, accessories"
    elif occasion.lower() == "gym":
        outfit += " + Activewear, sneakers"
    elif occasion.lower() == "beach":
        outfit += " + Swimwear, flip-flops"
    else:
        outfit += " + Comfortable footwear"

    return outfit

# Example usage
weather = input("What's the weather like? (sunny, rainy, cold): ")
occasion = input("What's the occasion? (formal, party, gym, beach): ")

suggested_outfit = recommend_outfit(weather, occasion)
print("\n👕 Recommended Outfit:")
print(suggested_outfit)
