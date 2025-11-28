from enum import unique
from sqlalchemy.orm import backref
from project import db, login_manager, bcrypt
from flask_login import UserMixin

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(user_id)

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String, nullable=False, unique=True)
    email = db.Column(db.String, nullable=False)
    hashed_password = db.Column(db.String, nullable=False)
    tasks = db.relationship('Task', backref='owned_user', lazy=True)
    subjects = db.relationship('Subject', backref='owned_user2', lazy=True)
    marks = db.relationship('Mark', backref='mark_owner', lazy=True)
    documents = db.relationship('Document', backref='document_owner', lazy=True)
    notes = db.relationship('Note', backref='note_owner', lazy=True)

    @property
    def password(self):
        return self.password

    @password.setter
    def password(self, password):
        self.hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

    def check_password(self, password):
        return bcrypt.check_password_hash(self.hashed_password, password)


    def __repr__(self):
        return '<User %r>' % self.id

class Task(db.Model):
    id=db.Column(db.Integer(), primary_key=True, autoincrement=True)
    subject=db.Column(db.String(), nullable=False)
    due_date=db.Column(db.DateTime(), nullable=False)
    status=db.Column(db.String(), nullable=False, default='incompleted')
    task=db.Column(db.String(), nullable=False)
    owner=db.Column(db.Integer(), db.ForeignKey('user.id'))

    def __repr__(self):
        return '<Task %r>' % self.id

class Subject(db.Model):
    id=db.Column(db.Integer(), primary_key=True, autoincrement=True)
    subject=db.Column(db.String(), nullable=False)
    subject_owner=db.Column(db.Integer(), db.ForeignKey('user.id'))
    marks=db.relationship('Mark', backref='mark_subject', lazy=True)

    def __repr__(self):
        return '<Subject %r>' % self.id

class Mark(db.Model):
    id=db.Column(db.Integer(), primary_key=True, autoincrement=True)
    type=db.Column(db.String(), nullable=False)
    mark=db.Column(db.Float(), nullable=False)
    weight=db.Column(db.Integer(), nullable=False)
    subject=db.Column(db.Integer(), db.ForeignKey('subject.id'))
    user=db.Column(db.Integer(), db.ForeignKey('user.id'))

    def __repr__(self):
        return '<Mark %r>' % self.id

class Document(db.Model):
    id=db.Column(db.Integer(), primary_key=True, autoincrement=True)
    name=db.Column(db.String(), nullable=False)
    user=db.Column(db.Integer(), db.ForeignKey('user.id'))
    notes = db.relationship('Note', backref='note_document', lazy=True)

    def __repr__(self):
        return '<Note %r>' % self.id

class Note(db.Model):
    id=db.Column(db.Integer(), primary_key=True, autoincrement=True)
    name=db.Column(db.String(), nullable=False)
    content=db.Column(db.String(), nullable=True)
    document=db.Column(db.String(), db.ForeignKey('document.name'))
    owner=db.Column(db.Integer, db.ForeignKey('user.id'))

    def __repr__(self):
        return '<Note %r>' % self.id