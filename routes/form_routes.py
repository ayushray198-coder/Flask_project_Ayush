from flask import Blueprint, redirect, render_template, request, url_for
from pymongo.errors import PyMongoError

from config.database import get_users_collection

form_bp = Blueprint("form", __name__)


@form_bp.route("/", methods=["GET"])
def index():
    return render_template("index.html", error=None, name="", email=""), 200


@form_bp.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()

    if not name or not email:
        return (
            render_template(
                "index.html",
                error="Name and email are required.",
                name=name,
                email=email,
            ),
            400,
        )

    try:
        get_users_collection().insert_one({"name": name, "email": email})
    except PyMongoError:
        return (
            render_template(
                "index.html",
                error="Unable to save your registration. Please try again later.",
                name=name,
                email=email,
            ),
            500,
        )

    return redirect(url_for("form.success"))


@form_bp.route("/success", methods=["GET"])
def success():
    return render_template("success.html"), 200
