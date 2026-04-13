import os

class Config:
    """Configuración base de la aplicación"""
    SQLALCHEMY_DATABASE_URI = os.getenv(
        'DATABASE_URL',
        'postgresql://db:admin123@localhost:5432/workshops_db'
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
