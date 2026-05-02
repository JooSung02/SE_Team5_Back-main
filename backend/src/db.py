from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    login_id = db.Column(db.String(50), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    nickname = db.Column(db.String(50), nullable=False)
    daily_target_count = db.Column(db.Integer, nullable=False, default=20)
    push_consent = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Word(db.Model):
    __tablename__ = 'words'
    word_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    english_word = db.Column(db.String(100), nullable=False)
    korean_meaning = db.Column(db.String(255), nullable=False)
    example_sentence = db.Column(db.Text, nullable=True)

class UserWordStatus(db.Model):
    __tablename__ = 'user_words_status'
    status_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), nullable=False)
    word_id = db.Column(db.Integer, db.ForeignKey('words.word_id', ondelete='CASCADE'), nullable=False)
    is_favorite = db.Column(db.Boolean, default=False)
    is_memorized = db.Column(db.Boolean, default=False)

class GameRecord(db.Model):
    __tablename__ = 'game_records'
    record_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'), nullable=False)
    total_words = db.Column(db.Integer, nullable=False)
    correct_answers = db.Column(db.Integer, nullable=False)
    played_at = db.Column(db.DateTime, default=datetime.utcnow)