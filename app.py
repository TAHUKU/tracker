from flask import Flask, render_template, request, jsonify
from controllers.tracker_controller import TrackerController
from database.db import init_db

app = Flask(__name__)
app.secret_key = "super-secret-key"

controller = TrackerController()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/track", methods=["POST"])
def track():
    data = request.get_json()
    number = data.get("number")

    if not number:
        return jsonify({"error": "Nomor tidak boleh kosong"})

    result = controller.track(number)
    return jsonify(result)

# WAJIB agar Gunicorn bisa baca
if __name__ != "__main__":
    init_db()

if __name__ == "__main__":
    app.run()
