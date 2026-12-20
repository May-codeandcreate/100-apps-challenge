
from flask import Flask, render_template, request, jsonify
from shared.calculator import calculate

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate_expression():

    data = request.get_json()
    expression = data.get("expression", "")

    try:
        result = calculate(expression)

        return jsonify({
            "result": result
        })

    except (ValueError, SyntaxError,
            ZeroDivisionError, OverflowError,
            RecursionError) as error:

        return jsonify({
            "error": str(error)
        }), 400


if __name__ == "__main__":
    app.run(debug=True, port=5001)
