from app import db, login_manager
from flask_login import UserMixin
from datetime import datetime

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum('admin', 'librarian', 'reader'), nullable=False, default='reader')
    phone = db.Column(db.String(15))
    gender = db.Column(db.Enum('male', 'female', 'other'))
    date_of_birth = db.Column(db.Date)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    reader = db.relationship('Reader', backref='user', uselist=False)
    staff = db.relationship('Staff', backref='user', uselist=False)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


class Reader(db.Model):
    __tablename__ = 'readers'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    reader_code = db.Column(db.String(10), unique=True, nullable=False)
    violation_count = db.Column(db.Integer, default=0)
    total_fine_amount = db.Column(db.Float, default=0.0)

    # Relationships
    loans = db.relationship('Loan', backref='reader', lazy='dynamic')


class Staff(db.Model):
    __tablename__ = 'staff'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    staff_code = db.Column(db.String(10), unique=True, nullable=False)