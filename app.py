from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Hello GitHub!</h1>
    <p>My Flask web application is working successfully.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)