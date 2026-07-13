from flask import Flask, render_template, request, jsonify
from weather import get_weather

## creates web server
app = Flask(__name__)

## when someone visits homepage / run the function below
@app.route('/')
## function that flask calls
def home():
    ## flask sends browser the html file
    return render_template("index.html")

## creates a new URL
## not a webpage but an API endpoint
@app.route("/weather", methods=["POST"])
def weather():

    ## read json sent from js
    data = request.get_json()

    city = data["city"]

    print(city)

    weather_data = get_weather(city)

    return jsonify(weather_data)

if __name__ == "__main__":
    app.run(debug=True)
    ## starts the server