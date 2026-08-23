import os
from dotenv import load_dotenv
from itsdangerous import BadSignature, SignatureExpired
from itsdangerous import URLSafeTimedSerializer

load_dotenv()


def _get_serializer() -> URLSafeTimedSerializer:
    """Create a token serializer using the application's secret key."""

    return URLSafeTimedSerializer(
        os.getenv("SECRET_KEY")
    )


def generate_email_verification_token(user_id: int) -> str:
    """Generate a token used to verify a user's email address."""

    serializer = _get_serializer()

    return serializer.dumps(
        {
            "user_id": user_id,
            "purpose": "email_verification",
        }
    )


def verify_email_verification_token(
    token: str,
    max_age: int = 3600,
) -> int | None:
    """
    Verify an email verification token.

    Returns:
        user_id if the token is valid.
        None if the token is invalid or expired.
    """

    serializer = _get_serializer()

    try:
        data = serializer.loads(
            token,
            max_age=max_age,
        )
    except (BadSignature, SignatureExpired):
        return None

    if data.get("purpose") != "email_verification":
        return None

    return data.get("user_id")


def generate_password_reset_token(user_id: int) -> str:
    """Generate a password reset token."""

    serializer = _get_serializer()

    return serializer.dumps(
        {
            "user_id": user_id,
            "purpose": "password_reset",
        }
    )


def verify_password_reset_token(
    token: str,
    max_age: int = 3600,
) -> int | None:
    """
    Verify a password reset token.

    Returns:
        user_id if valid.
        None if invalid or expired.
    """

    serializer = _get_serializer()

    try:
        data = serializer.loads(
            token,
            max_age=max_age,
        )
    except (BadSignature, SignatureExpired):
        return None

    if data.get("purpose") != "password_reset":
        return None

    return data.get("user_id")
