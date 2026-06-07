from flask import Flask, render_template, request
from calculator import BMI

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    bmi = None
    category = None
    error = None

    if request.method == "POST":
        try:
            weight = float(request.form["weight"])
            height = float(request.form["height"])

            obj = BMI(weight, height)

            bmi = obj.calculate_bmi()
            category = obj.get_bmi_category(bmi)

        except ValueError as e:
            error = str(e)

    return render_template(
        "index.html",
        bmi=bmi,
        category=category,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)