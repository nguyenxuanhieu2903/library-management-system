from app import db
from datetime import datetime

class Genre(db.Model):
    __tablename__ = 'genres'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)

    # Relationships
    books = db.relationship('Book', backref='genre', lazy='dynamic')


class Book(db.Model):
    __tablename__ = 'books'

    id = db.Column(db.Integer, primary_key=True)
    genre_id = db.Column(db.Integer, db.ForeignKey('genres.id'), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    publisher = db.Column(db.String(100))
    publish_year = db.Column(db.Integer)
    price = db.Column(db.Float)
    quantity = db.Column(db.Integer, default=1)
    quantity_available = db.Column(db.Integer, default=1)
    location = db.Column(db.String(50))
    status = db.Column(db.Enum('available', 'unavailable'), default='available')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    loans = db.relationship('Loan', backref='book', lazy='dynamic')