import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'secure-dev-fallback-key')
    
    # Fallback to SQLite, but easily overridden by PostgreSQL URL in production
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///urls.db')
    
    # Fix for SQLAlchemy 1.4+ compatibility
    if SQLALCHEMY_DATABASE_URI.startswith("postgres://"):
        SQLALCHEMY_DATABASE_URI = SQLALCHEMY_DATABASE_URI.replace("postgres://", "postgresql://", 1)
        
    SQLALCHEMY_TRACK_MODIFICATIONS = False