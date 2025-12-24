from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return "Watch Game of Thrones, it's good for your health"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
    