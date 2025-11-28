from flask_wtf import FlaskForm
from  wtforms import StringField, PasswordField, SubmitField, TextAreaField
from wtforms.fields.datetime import DateField, DateTimeField
from wtforms.fields.numeric import FloatField, IntegerField
from wtforms.validators import Length, EqualTo, DataRequired, ValidationError, Email, AnyOf, NumberRange
from project.models import Subject, User

class Register(FlaskForm):

    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('Username already exists')
    username = StringField(label = 'Username:', validators=[Length(min=2, max=30), DataRequired(message = "Username field should not be empty!")])
    email = StringField(label="Email: ", validators=[Email(), DataRequired(message = "Email field should not be empty!")])
    password = PasswordField(label = 'Password:', validators=[Length(min=6), DataRequired(message = "Password field should not be empty!")])
    confirmation = PasswordField(label = 'Password Confirmation:', validators=[EqualTo('password'), DataRequired(message = "Password confirmation field should not be empty!")])
    submit = SubmitField(label = 'Register')

class SignIn(FlaskForm):
    username = StringField(label = 'Username:', validators=[Length(min=2, max=30), DataRequired(message = "Username field should not be empty!")])
    password = PasswordField(label = 'Password:', validators=[Length(min=6), DataRequired(message = "Password field should not be empty!")])
    submit = SubmitField(label = 'Sign In')

class AddTask(FlaskForm):
    subject= StringField(label='Subject: ', validators=[DataRequired(message = "Subject field should not be empty!")])
    due_date=DateTimeField(label='Due Date(YYYY-MM-DD HH:MM:SS):', validators=[DataRequired(message = "Please enter a valid date and/or hour!")])
    task=StringField(label="Task: ", validators=[DataRequired(message = "Task field should not be empty!")])
    submit = SubmitField(label = 'Add Task')
       

class AddSubject(FlaskForm):
    subject= StringField(label='Subject: ', validators=[DataRequired(message = "Subject field should not be empty!")])
    submit = SubmitField(label = 'Add Subject')

class AddMark(FlaskForm):
    subject= StringField(label='Subject: ', validators=[DataRequired(message = "Subject field should not be empty!")])
    type= StringField(label='Type: ', validators=[DataRequired(message = "Type field should not be empty!")])
    mark=FloatField(label='Mark: ', validators=[NumberRange(min=0, max=100, message = "Please enter a mark between 0 and 100!"), DataRequired(message = "Mark field should not be empty!")])
    weight=IntegerField(label='Weight: ', validators=[NumberRange(min=0, max=100, message = "Please enter an integer weight between 0 and 100!"), DataRequired(message = "Weight field should not be empty!")])
    submit = SubmitField(label = 'Add Mark')

class EditMark(FlaskForm):
    type= StringField(label='Type: ', validators=[DataRequired(message = "Type field should not be empty!")])
    mark=FloatField(label='Mark: ', validators=[NumberRange(min=0, max=100, message = "Please enter a mark between 0 and 100!"), DataRequired(message = "Mark field should not be empty!")])
    weight=IntegerField(label='Weight: ', validators=[NumberRange(min=0, max=100, message = "Please enter an integer weight between 0 and 100!"), DataRequired(message = "Weight field should not be empty!")])
    submit = SubmitField(label = 'Edit Mark')

class AddDocument(FlaskForm):
    name= StringField(label='Name: ', validators=[DataRequired(message = "Name field should not be empty!")])
    submit = SubmitField(label = 'Add Note')

class AddNote(FlaskForm):
    document=StringField(label="Document: ", validators=[DataRequired(message = "Document field should not be empty!")])
    name= StringField(label='Name: ', validators=[DataRequired(message = "Name field should not be empty!")])
    submit = SubmitField(label = 'Add Note')

class AddContent(FlaskForm):
    content= TextAreaField(label='Content: ', validators=[DataRequired(message = "Content field should not be empty!")])
    submit = SubmitField(label = 'Add Content')

class ChangePassword(FlaskForm):
    oldPassword= PasswordField(label='Old Password: ', validators=[Length(min=6), DataRequired(message = "Old password field should not be empty!")])
    newPassword= PasswordField(label='New Password: ', validators=[Length(min=6), DataRequired(message = "New password field should not be empty!")])
    confirmation= PasswordField(label='Confirm New Password: ', validators=[EqualTo('newPassword'), DataRequired(message = "Password confirmation field should not be empty!")])
    submit = SubmitField(label = 'Change Password')