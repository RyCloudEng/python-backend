print("Flask app starting...")

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    print("Home route hit")
    return "Hello, Flask!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
