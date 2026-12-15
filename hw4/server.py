from typing import Any, Dict

from dotenv import dotenv_values
from flask import Flask, Response, jsonify, request

from controllers import operation

app = Flask(__name__)


def get_port() -> int:
    config = dotenv_values(".env")
    if "PORT" in config:
        return int(config["PORT"])
    return 5000


def get_debug() -> bool:
    config = dotenv_values(".env")
    if "DEBUG" in config:
        return config["DEBUG"] == "True"
    return False


@app.route("/")
def server_info() -> str:
    return "My server"


@app.route("/author")
def author() -> Response:
    author: Dict[str, Any] = {
        "name": "Zlata",
        "course": 2,
        "age": 19,
    }
    return jsonify(author)


@app.route("/sum")
def runner() -> Response:
    a = request.args.get('a', type=int)
    b = request.args.get('b', type=int)
    return jsonify({'sum': operation(a, b)})


if __name__ == "__main__":
    app.run(debug=get_debug(), port=get_port())
