from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Weather Report App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #eef4f8;
            text-align: center;
            padding: 50px;
        }

        .container {
            background: white;
            max-width: 500px;
            margin: auto;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
        }

        input {
            padding: 10px;
            width: 60%;
        }

        button {
            padding: 10px 20px;
            cursor: pointer;
        }

        .weather {
            margin-top: 25px;
        }

        .error {
            color: red;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>Weather Report App</h1>

    <p>Enter a city to get the current weather.</p>

    <form method="GET">
        <input
            type="text"
            name="city"
            placeholder="Enter city"
            value="{{ city or '' }}"
            required
        >

        <button type="submit">
            Get Weather
        </button>
    </form>

    {% if weather %}

    <div class="weather">
        <h2>{{ weather.city }}</h2>

        <p>
            Temperature:
            <strong>{{ weather.temperature }} °C</strong>
        </p>

        <p>
            Wind Speed:
            <strong>{{ weather.wind_speed }} km/h</strong>
        </p>
    </div>

    {% endif %}

    {% if error %}
        <p class="error">{{ error }}</p>
    {% endif %}

</div>

</body>
</html>
"""


@app.route("/")
def home():

    city = request.args.get("city")

    weather = None
    error = None

    if city:

        try:

            # Find latitude and longitude for the city
            geo_url = "https://geocoding-api.open-meteo.com/v1/search"

            geo_params = {
                "name": city,
                "count": 1,
                "language": "en",
                "format": "json"
            }

            geo_response = requests.get(
                geo_url,
                params=geo_params,
                timeout=10
            )

            geo_response.raise_for_status()

            geo_data = geo_response.json()

            if "results" not in geo_data:

                error = "City not found."

            else:

                location = geo_data["results"][0]

                latitude = location["latitude"]
                longitude = location["longitude"]

                city_name = location["name"]

                # Get current weather
                weather_url = "https://api.open-meteo.com/v1/forecast"

                weather_params = {
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": "temperature_2m,wind_speed_10m"
                }

                response = requests.get(
                    weather_url,
                    params=weather_params,
                    timeout=10
                )

                response.raise_for_status()

                data = response.json()

                current = data["current"]

                weather = {
                    "city": city_name,
                    "temperature": current["temperature_2m"],
                    "wind_speed": current["wind_speed_10m"]
                }

        except requests.RequestException:

            error = "Unable to retrieve weather information."

    return render_template_string(
        HTML,
        weather=weather,
        city=city,
        error=error
    )


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=8000
    )