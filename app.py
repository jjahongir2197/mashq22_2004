
@app.route("/user17", methods=["GET", "POST"])
def user17():
    if request.method == "POST":
        age = request.form.get("age")
        city = request.form.get("city")

        return render_template(
            "result17.html",
            age=age,
            city=city
        )

    return render_template("index17.html")
