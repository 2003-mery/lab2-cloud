from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return f"Service Models Lab 2 - {os.getenv('APP_MESSAGE', 'Hello')}"

@app.route("/health")
def health():
    return "OK"

if __name__ == "__main__":
    app.run()
