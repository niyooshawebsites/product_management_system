from flask import current_app, render_template, url_for
from werkzeug.security import check_password_hash, generate_password_hash
from flask_email import EmailMessage

from app.extensions import db
from app.models.user import User

from .tokens import (
    generate_email_verification_token,
    generate_password_reset_token,
)


def register_user(email: str, password: str) -> User:
    """
    Create and save a new user.

    Raises:
        ValueError: If an account with the email already exists.
    """

    email = email.strip().lower()

    existing_user = User.query.filter_by(email=email).first()

    if existing_user is not None:
        raise ValueError("An account with this email already exists.")

    user = User(
        email=email,
        password_hash=generate_password_hash(password),
        is_verified=False,
        is_active=True,
    )

    db.session.add(user)
    db.session.commit()

    return user


def authenticate_user(email: str, password: str) -> User | None:
    """
    Authenticate a user using email and password.

    Returns:
        User object if credentials are valid.
        None otherwise.
    """

    email = email.strip().lower()

    user = User.query.filter_by(email=email).first()

    if user is None:
        return None

    if not user.is_active:
        return None

    if not check_password_hash(user.password_hash, password):
        return None

    return user


def verify_user_email(user: User) -> None:
    """Mark a user's email address as verified."""

    user.is_verified = True

    db.session.commit()


def change_user_password(
    user: User,
    new_password: str,
) -> None:
    """Change a user's password."""

    user.password_hash = generate_password_hash(new_password)

    db.session.commit()


def create_email_verification_url(user: User) -> str:
    """Create the URL sent to the user for email verification."""

    token = generate_email_verification_token(user.id)

    return url_for(
        "auth.verify_email",
        token=token,
        _external=True,
    )


def create_password_reset_url(user: User) -> str:
    """Create the URL sent to the user for password reset."""

    token = generate_password_reset_token(user.id)

    return url_for(
        "auth.reset_password",
        token=token,
        _external=True,
    )


def send_verification_email(user: User) -> None:
    """
    Send the email verification message.

    This function assumes Flask-Mail is configured.
    """

    verification_url = create_email_verification_url(user)

    message = EmailMessage(
        subject="Verify your email address",
        recipients=[user.email],
    )

    message.body = render_template(
        "auth/emails/verify_email.txt",
        user=user,
        verification_url=verification_url,
    )

    mail = current_app.extensions["mail"]
    mail.send(message)


def send_password_reset_email(user: User) -> None:
    """Send a password reset email."""

    reset_url = create_password_reset_url(user)

    message = EmailMessage(
        subject="Reset your password",
        recipients=[user.email],
    )

    message.body = render_template(
        "auth/emails/password_reset.txt",
        user=user,
        reset_url=reset_url,
    )

    mail = current_app.extensions["mail"]
    mail.send(message)
