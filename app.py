from flask import Flask, render_template, request

app = Flask(__name__)

def get_letter_grade(percent):
    if percent >= 90:
        return "A"
    elif percent >= 80:
        return "B"
    elif percent >= 70:
        return "C"
    elif percent >= 60:
        return "D"
    else:
        return "F"

@app.route("/", methods=["GET", "POST"])
def index():
    final_grade = None
    letter = None
    warning = None

    if request.method == "POST":
        sections = []
        total_weight = 0
        final_grade = 0

        section_names = request.form.getlist("section_name")
        weights = request.form.getlist("weight")
        grades = request.form.getlist("grade")

        for name, w, g in zip(section_names, weights, grades):
            if not name or not w or not g:
                continue
            w, g = float(w), float(g)
            contribution = (w / 100) * g
            sections.append((name, w, g, contribution))
            final_grade += contribution
            total_weight += w

        if total_weight != 100:
            warning = f"⚠️ Total weight = {total_weight}%. It should equal 100%."
        
        letter = get_letter_grade(final_grade)

        return render_template(
            "index.html",
            sections=sections,
            final_grade=final_grade,
            letter=letter,
            warning=warning
        )

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
