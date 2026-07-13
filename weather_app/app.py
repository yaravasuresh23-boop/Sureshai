from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    error = None

    if request.method == "POST":
        city = request.form.get("city")

        if city:
            geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

            geo_res = requests.get(geo_url).json()

            if "results" not in geo_res:
                error = "City not found"
            else:
                lat = geo_res["results"][0]["latitude"]
                lon = geo_res["results"][0]["longitude"]

                weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,precipitation"

                weather_res = requests.get(weather_url).json()

                current = weather_res["current"]

                weather_data = {
                    "city": city.title(),
                    "temp": current["temperature_2m"],
                    "humidity": current["relative_humidity_2m"],
                    "weather": "Live Weather"
                }

    return render_template("index.html", weather=weather_data, error=error)


if __name__ == "__main__":
    app.run(debug=True)