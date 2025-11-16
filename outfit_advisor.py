def suggest_outfit(temp, condition):
    condition = condition.lower()

    if temp >= 30:
        if "rain" in condition:
            return "Light clothes and an umbrella ☔"
        return "Wear light cotton clothes 👕"
    elif 20 <= temp < 30:
        if "rain" in condition:
            return "Carry an umbrella and wear a jacket ☔🧥"
        return "Light shirt and jeans should be fine 👔👖"
    elif 10 <= temp < 20:
        return "Wear a sweater or light jacket 🧥"
    else:
        return "Bundle up! It's cold ❄️🧣🧤"
