from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My Cloud App</title>
  <style>
    body { font-family: Verdana, sans-serif; background: #eaf4fb; color: #12324a;
           max-width: 28rem; margin: 3rem auto; padding: 0 1rem; }
    input, button { font: inherit; padding: .5rem; margin-top: .5rem; }
    button { background: #12324a; color: white; border: 0; cursor: pointer; }
  </style>
</head>
<body>
  <h1>Welcome to My Cloud App</h1>
  <form method="post">
    <label for="name">Your name</label><br>
    <input id="name" name="name" required>
    <button type="submit">Greet me</button>
  </form>
  {% if name %}<h2>Hello, {{ name }}!</h2>{% endif %}
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    name = request.form.get("name", "").strip()
    return render_template_string(PAGE, name=name)


if __name__ == "__main__":
    app.run()
