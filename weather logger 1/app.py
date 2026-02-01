from flask import Flask, render_template, request, jsonify
import requests
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
app = Flask(__name__, template_folder=os.path.join(current_dir, "templates"), static_folder=os.path.join(current_dir, "static"))

API_KEY = "91474154b37095c7ab33fcc9d4641cbc"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/weather", methods=["POST"])
def weather():
    data = request.json
    city = data.get("city")

    #SAVE SEARCH
    with open("history.txt","a") as f:
        f.write(city+"\n")

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    weather = response.json()

    if weather.get("cod") != 200:
        return jsonify({"error": "City not found"})

    rainfall = weather.get("rain", {}).get("1h", 0)
    weather_data = {
        "city": weather["name"],
        "temperature": weather["main"]["temp"],
        "humidity": weather["main"]["humidity"],
        "wind": round(weather["wind"]["speed"] * 3.6, 2),
        "rainfall": rainfall
    }
    with open("history.txt","r")as f:
        history=f.read().splitlines()
    weather_data["history"]=history

    return jsonify(weather_data)

# New dashboard route that accepts city as query parameter
@app.route("/dashboard")
def dashboard_page():
    city = request.args.get("city")
    if not city:
        return render_template("index.html", error="Please enter a city first.")

    # Call OpenWeatherMap API
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        return render_template("index.html", error="City not found")

    rainfall = data.get("rain", {}).get("1h", 0)

    weather_data = {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "wind": round(data["wind"]["speed"] * 3.6, 2),
        "rainfall": rainfall
    }

    # Pass weather to template
    return render_template("dashboard.html", weather=weather_data)

# Clothing page
@app.route("/clothing")
def clothing_page():
    city = request.args.get("city")
    if not city:
        message = "Enter a city on the home page to get clothing suggestions."
        return render_template("clothing.html", message=message)

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") != 200:
        message = "City not found."
        return render_template("clothing.html", message=message)

    temp = data["main"]["temp"]

    # Clothing suggestions based on temperature
    if temp >= 30:
        suggestion = "Wear light clothing, T-shirts and shorts."
    elif 20 <= temp < 30:
        suggestion = "Light long sleeves, comfortable pants."
    elif 10 <= temp < 20:
        suggestion = "Wear a jacket or sweater."
    else:
        suggestion = "Heavy jacket, coat, and warm clothing needed."

    return render_template("clothing.html", suggestion=suggestion, city=city)
# Maps page
@app.route("/maps")
def maps_page():
    return render_template("maps.html")

# Weather info page
@app.route("/weather-info")
def weather_info_page():
    return render_template("weather-info.html")

# This runs the Flask app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)


















































































































    