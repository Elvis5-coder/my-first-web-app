from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Hello, GitHub! 🚀</h1>
    <p>This is my first Flask web app.</p>
    <p>Built with Python + Flask + VS Code.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)