from datetime import datetime
from flask_sqlalchemy import SQLAlchemy  # type: ignore[import]

db = SQLAlchemy()

class URL(db.Model):
    # Error Fix: 'tablename' should be '__tablename__'
    __tablename__ = 'urls'

    id = db.Column(db.Integer, primary_key=True)
    original_url = db.Column(db.Text, nullable=False, index=True)
    short_code = db.Column(db.String(10), unique=True, nullable=False, index=True)
    custom_alias = db.Column(db.String(50), unique=True, nullable=True, index=True)
    clicks = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_visited = db.Column(db.DateTime, nullable=True)

    # Professional touch: Added __repr__ for better debugging in console
    def __repr__(self):
        return f"<URL {self.short_code} -> {self.original_url}>"

    def to_dict(self):
        return {
            'id': self.id,
            'original_url': self.original_url,
            'short_code': self.custom_alias or self.short_code,
            'clicks': self.clicks,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'last_visited': self.last_visited.strftime('%Y-%m-%d %H:%M:%S') if self.last_visited else 'Never'
        }