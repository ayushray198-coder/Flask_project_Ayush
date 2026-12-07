import json
from pathlib import Path

from flask import Blueprint, jsonify

api_bp = Blueprint("api", __name__)

USERS_FILE = Path(__file__).resolve().parent.parent / "data" / "users.json"


@api_bp.route("/api", methods=["GET"])
def get_users():
    try:
        with open(USERS_FILE, encoding="utf-8") as file:
            users = json.load(file)
        return jsonify(users), 200
    except (OSError, json.JSONDecodeError):
        return jsonify({"error": "Unable to read user data."}), 500
