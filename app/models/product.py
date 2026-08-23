from datetime import datetime, timezone
from app.extensions import db

class Product(db.Model):
    __tablename__ = 'products'
    
    id = db.Column(
        db.Integer,
        primary_key = True
    )
    
    title = db.Column(
        db.String(255),
        unique = True,
        nullable = False
    )
    
    description = db.Column(
        db.Text,
        nullable = False
    )
    
    price = db.Column(
        db.Numeric(10, 2),
        nullable = False
    )
    
    # this is not a db column
    # so images has relationship with ProductImage model
    # so we can access product.images => Go find the ProductImage records belonging to this product.
    images = db.relationship(
        "ProductImage",
        back_populates = "product",
        cascade = "all, delete-orphan",
        lazy = True
    )
    
    created_at = db.Column(
        db.DateTime(timezone = True),
        default = lambda: datetime.now(timezone.utc),
        nullable  = False
    )
    
    updated_at = db.Column(
        db.DateTime(timezone = True),
        default = lambda: datetime.now(timezone.utc),
        onupdate = lambda: datetime.now(timezone.utc),
        nullable = False
    )