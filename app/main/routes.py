from flask import Blueprint, render_template

main_bp = Blueprint("auth", __name__, url_prefix="auth")

@main_bp.route("/")
def home():
    return render_template('main/index.html')