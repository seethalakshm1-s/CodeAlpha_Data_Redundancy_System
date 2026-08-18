from flask import Flask, request, jsonify, render_template
from flask_cors import CORS

from database import collection
from validator import validate_record
from duplicate_detector import is_duplicate

app = Flask(__name__)
CORS(app)


# ---------------- HOME PAGE ----------------

@app.route("/")
def home():
    return render_template("index.html")


# ---------------- ADD RECORD ----------------

@app.route("/api/add", methods=["POST"])
def add_data():

    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "message": "No data received."
        }), 400

    record = {
        "id": data.get("id"),
        "name": data.get("name", "").strip(),
        "email": data.get("email", "").strip(),
        "phone": data.get("phone", "").strip(),
        "address": data.get("address", "").strip()
    }

    # Convert ID to integer
    try:
        record["id"] = int(record["id"])
    except (ValueError, TypeError):
        return jsonify({
            "success": False,
            "message": "Invalid ID."
        }), 400

    # Validate record
    if not validate_record(record):

        return jsonify({
            "success": False,
            "message": "Invalid data. Please check all fields."
        }), 400

    # Check duplicate
    if is_duplicate(collection, record):

        return jsonify({
            "success": False,
            "duplicate": True,
            "message": "Duplicate data detected. Record was not added."
        }), 409

    # Insert unique record
    collection.insert_one(record)

    return jsonify({
        "success": True,
        "message": "Unique and verified record added successfully."
    }), 201


# ---------------- GET RECORDS ----------------

@app.route("/api/records", methods=["GET"])
def get_records():

    records = list(
        collection.find(
            {},
            {"_id": 0}
        )
    )

    return jsonify(records)


# ---------------- HEALTH CHECK ----------------

@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({
        "status": "Backend is running"
    })


# ---------------- RUN APP ----------------

if __name__ == "__main__":
    app.run(
        debug=True,
        port=5000
    )