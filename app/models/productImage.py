from app.extensions import db
from datetime import datetime, timezone

class ProductImage(db.Model):
    __tablename__ = "product_images"
    
    id = db.Column(
        db.Integer,
        primary_key = True
    )
    
    product_id = db.Column(
        db.Integer,
        db.ForeignKey('products.id', ondelete="CASCADE"),
        nullable = False
    )
    
    image_url = db.Column(
        db.String(500),
        nullable = False
    )
    
    is_featured = db.Column(
        db.Boolean,
        default = False,
        nullable = False
    )
    
    sort_order = db.Column(
        db.Integer,
        default = 0,
        nullable = False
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
    
    product = db.relationship(
        "Product",
        back_populates = "images"
    )
    
    # only one feature image per product 
    __table_args__ = (
        db.Index(
            "uq_product_feature_image",
            "product_id",
            unique = True,
            postgresql_where = db.text("is_featured = True")
        )
    )