from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    weather = {
        "city": "New York",
        "temperature": "26°C",
        "description": "Partly Cloudy"
    }

    return render_template("index.html", weather=weather)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)