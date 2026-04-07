from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Grade System V1</title>
</head>
<body>
    <h2>Grade System - V1</h2>
    <h3>Enter Marks</h3>

    <form method="post">
        <label>Subject 1 Marks:</label>
        <input type="number" name="sub1" required><br><br>

        <label>Subject 2 Marks:</label>
        <input type="number" name="sub2" required><br><br>

        <label>Subject 3 Marks:</label>
        <input type="number" name="sub3" required><br><br>

        <button type="submit">Submit</button>
    </form>

    {% if sub1 is not none %}
        <h3>Entered Marks</h3>
        <p>Subject 1: {{ sub1 }}</p>
        <p>Subject 2: {{ sub2 }}</p>
        <p>Subject 3: {{ sub3 }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    sub1 = sub2 = sub3 = None

    if request.method == "POST":
        sub1 = request.form["sub1"]
        sub2 = request.form["sub2"]
        sub3 = request.form["sub3"]

    return render_template_string(HTML, sub1=sub1, sub2=sub2, sub3=sub3)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)