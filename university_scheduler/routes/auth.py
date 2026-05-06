from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user

from models.user import User


auth_bp = Blueprint("auth", __name__, template_folder="../templates/auth")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("index"))

    if request.method == "POST":
        from flask import current_app
        email_or_username = request.form.get("email")
        password = request.form.get("password")
        current_app.logger.info(f"Login attempt for {email_or_username}")

        user = User.query.filter(
            (User.email == email_or_username) | (User.username == email_or_username)
        ).first()
        
        if user:
            current_app.logger.info(f"User found: {user.username}, Role: '{user.role}'")
            if user.check_password(password):
                current_app.logger.info("Password check passed")
                login_user(user)
                current_app.logger.info("login_user called")
                return redirect(url_for("index"))
            else:
                current_app.logger.warning("Password check FAILED")
        else:
            current_app.logger.warning("User NOT found")
            
        flash("Invalid credentials", "danger")

    return render_template("auth/login.html")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form.get("email")
        username = request.form.get("username")
        password = request.form.get("password")
        role = request.form.get("role", User.ROLE_VIEWER)
        if role not in User.ROLE_CHOICES:
            role = User.ROLE_VIEWER

        if not email or not username or not password:
            flash("All fields are required", "danger")
            return render_template("auth/register.html")

        # Check if user already exists
        existing = User.query.filter(
            (User.email == email) | (User.username == username)
        ).first()
        if existing:
            flash("User with this email or username already exists", "danger")
            return render_template("auth/register.html")

        user = User(email=email, username=username, role=role)
        user.set_password(password)

        from extensions import db
        db.session.add(user)
        db.session.commit()

        flash("Account created, you can now log in", "success")
        return redirect(url_for("auth.login"))

    return render_template("auth/register.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
