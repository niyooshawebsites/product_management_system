from datetime import datetime, timezone
from app.extensions import db

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(
        db.Integer,
        primary_key = True
    )
    
    username = db.Column(
        db.String(100),
        unique = True,
        nullable = False
    )
    
    email = db.Column(
        db.String(255),
        unique = True,
        nullable = False
    )
    
    password = db.Column(
        db.String(255),
        nullable = False
    )
    
    is_verified = db.Column(
        db.Boolean,
        default = False
    )
    
    created_at = db.Column(
        db.DateTime(timezone = True),
        default = lambda: datetime.now(timezone.utc),
        nullable = False
    )
    
    updated_at = db.Column(
        db.DateTime(timezone = True),
        default = lambda: datetime.now(timezone.utc),
        onupdate = lambda: datetime.now(timezone.utc),
        nullable = False
    )