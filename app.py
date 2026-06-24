from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():

    name = request.form["name"]
    age = request.form["age"]
    gender = request.form["gender"]
    rating = request.form["rating"]
    suggestion = request.form["suggestion"]

    with open("responses.txt", "a") as file:
        file.write(f"{name},{age},{gender},{rating},{suggestion}\n")

    total = 0
    count = 0

    with open("responses.txt", "r") as file:
        for line in file:
            data = line.strip().split(",")
            total += int(data[3])
            count += 1

    average = round(total / count, 2)

    return render_template(
        "result.html",
        average=average,
        total=count,
        rating=rating,
        name=name
    )

if __name__ == "__main__":
    app.run(debug=True)