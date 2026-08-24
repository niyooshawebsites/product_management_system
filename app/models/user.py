from flask_login import UserMixin
from datetime import datetime, timezone
from app.extensions import db, login_manager

class User(UserMixin, db.Model):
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
    
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))