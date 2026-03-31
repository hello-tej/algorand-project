import sys
import os

from flask import Flask, request, jsonify
from flask_cors import CORS

# -------------------------------
# Flask Setup
# -------------------------------
app = Flask(__name__)
CORS(app)

# -------------------------------
# TEMP STORAGE (LOCAL)
# -------------------------------
total_savings = 0

# -------------------------------
# Deposit API
# -------------------------------
@app.route("/deposit", methods=["POST"])
def deposit():
    global total_savings
    try:
        data = request.json
        amount = int(data["amount"])

        total_savings += amount

        print("Deposited:", amount)
        print("Total Savings:", total_savings)

        return jsonify({
            "status": "success",
            "deposited": amount,
            "total_savings": total_savings
        })

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"error": str(e)}), 500


# -------------------------------
# Get Savings API
# -------------------------------
@app.route("/savings", methods=["GET"])
def get_savings():
    return jsonify({
        "total_savings": total_savings
    })


# -------------------------------
# Root (for testing)
# -------------------------------
@app.route("/", methods=["GET"])
def home():
    return "Backend is running ✅"


# -------------------------------
# Run Server
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)