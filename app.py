from flask import Flask, request, jsonify, render_template
import os
from database import get_db_connection
from ml_model.predict import detect_plastic

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():

    image = request.files["image"]
    # latitude = request.form["latitude"]
    # longitude = request.form["longitude"]
    latitude = float(request.form["latitude"])
    longitude = float(request.form["longitude"])

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], image.filename)
    image.save(filepath)

    # ML prediction
    result = detect_plastic(filepath)

    severity = result["severity"]

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO reports (user_id,image_path,latitude,longitude,severity,status) VALUES (%s,%s,%s,%s,%s,%s)",
        (1, filepath, latitude, longitude, severity, "pending")
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Report submitted",
        "severity": severity
    })


@app.route("/reports")
def reports():

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM reports")

    data = cursor.fetchall()

    conn.close()

    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)