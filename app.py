import os
from dotenv import load_dotenv
from flask import Flask, render_template

load_dotenv()

app = Flask(__name__)

# Read env variables (fall back to defaults for local dev if not provided)
APP_MESSAGE = os.getenv("APP_MESSAGE")
APP_HEALTH = os.getenv("APP_HEALTH")

print(APP_MESSAGE, APP_HEALTH)

@app.route("/")
def home():
    return render_template("index.html", title="Home", content=APP_MESSAGE)

@app.route("/health")
def health():
    return render_template("index.html", title="Health", content=APP_HEALTH)


if __name__ == '__main__':
    port = 5000
    # debug=False by default; change if you need debug
    app.run(host='0.0.0.0', port=port)