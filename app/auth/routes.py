from flask import (
    flash,
    redirect,
    render_template,
    session,
    url_for,
)

from app.models.user import User

from . import auth_bp

from .forms import (
    ForgotPasswordForm,
    LoginForm,
    RegistrationForm,
    ResetPasswordForm,
)
from .services import (
    authenticate_user,
    change_user_password,
    register_user,
    send_password_reset_email,
    send_verification_email,
    verify_user_email,
)
from .tokens import (
    verify_email_verification_token,
    verify_password_reset_token,
)

from flask import Blueprint

auth_bp = Blueprint("auth", __name__, url_prefix="auth")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    """Register a new user."""

    form = RegistrationForm()

    if form.validate_on_submit():
        try:
            user = register_user(
                email=form.email.data,
                password=form.password.data,
            )

            send_verification_email(user)

        except ValueError as exc:
            flash(str(exc), "danger")

            return render_template(
                "auth/register.html",
                form=form,
            )

        except Exception:
            flash(
                "Your account was created, but we could not "
                "send the verification email. Please try again later.",
                "warning",
            )

        flash(
            "Account created successfully. "
            "Please check your email to verify your account.",
            "success",
        )

        return redirect(url_for("auth.login"))

    return render_template(
        "auth/register.html",
        form=form,
    )


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    """Log an existing user into the application."""

    form = LoginForm()

    if form.validate_on_submit():
        user = authenticate_user(
            email=form.email.data,
            password=form.password.data,
        )

        if user is None:
            flash(
                "Invalid email or password.",
                "danger",
            )

            return render_template(
                "auth/login.html",
                form=form,
            )

        if not user.is_verified:
            flash(
                "Please verify your email address before logging in.",
                "warning",
            )

            return render_template(
                "auth/login.html",
                form=form,
            )

        session.clear()

        session["user_id"] = user.id

        flash(
            "You have been logged in successfully.",
            "success",
        )

        return redirect(url_for("main.index"))

    return render_template(
        "auth/login.html",
        form=form,
    )


@auth_bp.route("/logout", methods=["POST"])
def logout():
    """Log the current user out."""

    session.clear()

    flash(
        "You have been logged out.",
        "success",
    )

    return redirect(url_for("auth.login"))


@auth_bp.route("/verify-email/<token>", methods=["GET"])
def verify_email(token: str):
    """Verify a user's email address."""

    user_id = verify_email_verification_token(token)

    if user_id is None:
        flash(
            "The verification link is invalid or has expired.",
            "danger",
        )

        return redirect(url_for("auth.login"))

    user = User.query.get(user_id)

    if user is None:
        flash(
            "The user account could not be found.",
            "danger",
        )

        return redirect(url_for("auth.login"))

    if user.is_verified:
        flash(
            "Your email address has already been verified.",
            "info",
        )

        return redirect(url_for("auth.login"))

    verify_user_email(user)

    flash(
        "Your email address has been verified. "
        "You can now log in.",
        "success",
    )

    return redirect(url_for("auth.login"))


@auth_bp.route(
    "/forgot-password",
    methods=["GET", "POST"],
)
def forgot_password():
    """Request a password reset email."""

    form = ForgotPasswordForm()

    if form.validate_on_submit():
        email = form.email.data.strip().lower()

        user = User.query.filter_by(
            email=email
        ).first()

        # Deliberately use the same response whether
        # the email exists or not.
        if user is not None and user.is_active:
            try:
                send_password_reset_email(user)
            except Exception:
                pass

        flash(
            "If an account exists for that email address, "
            "you will receive a password reset link.",
            "info",
        )

        return redirect(url_for("auth.login"))

    return render_template(
        "auth/forgot_password.html",
        form=form,
    )


@auth_bp.route(
    "/reset-password/<token>",
    methods=["GET", "POST"],
)
def reset_password(token: str):
    """Reset a user's password."""

    user_id = verify_password_reset_token(token)

    if user_id is None:
        flash(
            "The password reset link is invalid or has expired.",
            "danger",
        )

        return redirect(url_for("auth.forgot_password"))

    user = User.query.get(user_id)

    if user is None or not user.is_active:
        flash(
            "The password reset link is invalid.",
            "danger",
        )

        return redirect(url_for("auth.forgot_password"))

    form = ResetPasswordForm()

    if form.validate_on_submit():
        change_user_password(
            user=user,
            new_password=form.password.data,
        )

        flash(
            "Your password has been reset successfully. "
            "You can now log in.",
            "success",
        )

        return redirect(url_for("auth.login"))

    return render_template(
        "auth/reset_password.html",
        form=form,
    )
