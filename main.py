from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate_bmi():
    try:
        weight = float(request.form.get("weight"))
        height = float(request.form.get("height"))
        unit = request.form.get("unit")

        if unit == "cm":
            height = height / 100

        if weight <= 0 or height <= 0:
            return render_template("index.html", error="Please enter valid positive values.")

        bmi = weight / (height ** 2)
        bmi = round(bmi, 2)

        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 25:
            category = "Normal weight"
        elif bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"

        return render_template("result.html", bmi=bmi, category=category, weight=weight, height=height)

    except ValueError:
        return render_template("index.html", error="Please enter valid numbers.")

if __name__ == "__main__":
    app.run(debug=True)