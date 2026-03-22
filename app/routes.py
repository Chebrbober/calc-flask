from flask import render_template, request
from app import app


@app.route("/", methods=["GET", "POST"])
def calculate():
    result = None
    if request.method == "POST":
        try:
            num1 = float(request.form["num1"])
            num2 = float(request.form["num2"])
            operation = request.form["operation"]

            if operation == "add":
                result == num1 + num2
            elif operation == "subtract":
                result = num1 - num2
            elif operation == "multiply":
                result = num1 * num2
            elif operation == "divide":
                result = num1 / num2
        except (ValueError, ZeroDivisionError):
            result = "Error"
    return render_template("calculator.html", result=result)
