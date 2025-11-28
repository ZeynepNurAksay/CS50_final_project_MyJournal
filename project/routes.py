import datetime
from flask_mail import Message
from wtforms.validators import ValidationError
from project import app, db, mail
from flask import render_template, redirect, url_for, flash
from project.models import Document, Note, Subject, User, Task, Mark
from project.forms import AddContent, AddDocument, AddNote, AddSubject, AddTask, ChangePassword, EditMark, Register, SignIn, AddMark
from flask_login import login_user, current_user, logout_user
from datetime import date

# returns the home page
@app.route("/")
def index():
    return render_template('index.html')

# will show you all the tasks that user submitted
@app.route("/MyTasks")
def myTasks():

    # user should be signed in to use this module
    if current_user.is_authenticated:

        # will filter the user's task only and order them by task's status and due_date
        tasks = Task.query.filter_by(owner=current_user.id).order_by(Task.status.desc(), Task.due_date)
    
        # this variable is required to calculate days left in html
        now = datetime.datetime.now().replace(microsecond=0)

        return render_template('MyTasks.html', tasks=tasks, now=now)
    else:
        # if the user is not authenticated it will direct user to sign in page
        return redirect(url_for('signIn'))

        
# it creates an account for a new user
@app.route("/register", methods=['GET', 'POST'])
def register():
    # the Register() form from forms.py is called
    form = Register()

    # if the form submitted the user will be added to user table
    if form.validate_on_submit():
        user = User(username=form.username.data, email= form.email.data, password=form.password.data)
    
        db.session.add(user)
        db.session.commit()
        # to let user to log in
        login_user(user)
        flash('You are registered!', category='info')

        # A confirmation mail sent to the email that user submitted
        msg=Message('Confirmation Email', recipients=[form.email.data])
        msg.body ='You are registered as ' + form.username.data + ' to MyJournal successfully!'
        mail.send(msg)
        flash('Check your mail inbox!', category='info')
        return redirect(url_for('index'))

    # if an input is entered in wrong format, this if statement will return the error
    if form.errors != {}:
        for error in form.errors.values():
            flash(error, category='danger')

    return render_template('register.html', form=form)

# if user already have an account, user just needs to sign in
@app.route("/signIn", methods=['GET', 'POST'])
def signIn():
    # the SignIn() form from forms.py is called
    form = SignIn()

    # if the form submitted the user will be signed in
    if form.validate_on_submit():
        # the username should be unique, so it can be filtered by username
        user = User.query.filter_by(username=form.username.data).first()

        # if user exists and entered the correct password, user can log in
        if user and user.check_password(password=form.password.data):
            login_user(user)
            flash('You are signed in!', category='info')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or invalid password!', category='danger')
    return render_template('signIn.html', form=form)

# sign outs the user
@app.route('/signOut')
def signOut():
    logout_user()
    flash('You are signed out!', category='info')
    return redirect(url_for('index'))


# adds a new task to task table
@app.route('/addTask', methods=['GET', 'POST'])
def addTask():
    # the AddTask() form from forms.py is called
    form = AddTask()

    # if the form submitted the task will be added to task table
    if form.validate_on_submit():
    
        # only a later date than today could be submitted
        if datetime.datetime.now().replace(microsecond=0) > form.due_date.data:
            flash('Please enter a date later than today!', category='danger')
            return redirect(url_for('addTask'))
        else:
            # adds task to task table
            task = Task(subject=form.subject.data, due_date= form.due_date.data, task=form.task.data, owner=current_user.id)
    
            db.session.add(task)
            db.session.commit()
            
        return redirect(url_for('myTasks'))

    # if an input is entered in wrong format, this if statement will return the error
    if form.errors != {}:
        for error in form.errors.values():
            flash(error, category='danger')

    return render_template('addTask.html', form=form)

# change status of task to completed when clicked the button
@app.route('/changeStatusToCompleted/<tid>', methods=['GET', 'POST'])
def changeStatusToCompleted(tid):
    task = Task.query.filter_by(id=tid).first()
    if task:
        task.status = 'completed'
        db.session.commit()
    return redirect(url_for('myTasks'))


# change status of task to incompleted when clicked the button
@app.route('/changeStatusToIncompleted/<tid>', methods=['GET', 'POST'])
def changeStatusToIncompleted(tid):
    task = Task.query.filter_by(id=tid).first()
    if task:
        task.status = 'incompleted'
        db.session.commit()
    return redirect(url_for('myTasks'))

# will show you all the subjects that user submitted
@app.route('/MySubjects')
def mySubjects():

    # user should be signed in to use this module
    if current_user.is_authenticated:
        # will filter the user's subjects only
        subjects = Subject.query.filter_by(subject_owner=current_user.id)
        return render_template('MySubjects.html', subjects=subjects)
    else:
        return redirect(url_for('signIn'))

# adds a new subject to subject table
@app.route('/addSubjects', methods=['GET', 'POST'])
def addSubjects():

    # the AddSubject() form from forms.py is called
    form = AddSubject()

    # if the form submitted the subject will be added to subject table 
    if form.validate_on_submit():
        subject = Subject(subject=form.subject.data, subject_owner=current_user.id)
        subjects = Subject.query.filter_by(subject_owner=current_user.id)

        # if another subject with the same name exitsts it will give user an error
        for s in subjects:
            if s.subject == form.subject.data:
                flash('subject already exists', category='danger') 
                return redirect(url_for('mySubjects'))
        
        # subject is added
        db.session.add(subject)
        db.session.commit()
        return redirect(url_for('mySubjects'))

    return render_template('addSubject.html', form=form)

# will show you all the marks of the current subject that user submitted
@app.route('/myMarks/<subject_name>')
def myMarks(subject_name):
    # will filter the user's and subject's notes only
    marks = Mark.query.filter_by(subject=subject_name, user=current_user.id)
    
    # this variables will used in calculating the avarage
    weight = 0
    grade = 0
    avg=0

    for m in marks:
        weight += m.weight

    if weight == 0:

        return redirect(url_for('addMarks'))

    for m in marks:
        grade += (m.mark * m.weight)

    avg = grade/weight
    return render_template('MyMarks.html', marks=marks, weight=weight, avg=avg, subject_name=subject_name)

# adds a new mark to marks table
@app.route('/addMarks', methods=['GET', 'POST'])
def addMarks():
    # the AddMark() form from forms.py is called
    form = AddMark()
    weight = 0

    # if the form submitted the mark will be added to mark table 
    if form.validate_on_submit():
        mark = Mark(type=form.type.data, mark=form.mark.data, weight=form.weight.data, subject=form.subject.data, user=current_user.id)
        marks = Mark.query.filter_by(subject=form.subject.data, user=current_user.id)

        # if an assignment name already exists the mark will not be added
        for m in marks:
            if m.type == form.type.data:
                flash('Assignment name already exists', category='danger') 
                return redirect(url_for('myMarks', subject_name = form.subject.data))

        for m in marks:
            weight += m.weight

        # if the total weight is passed 100 the mark will not be added
        if weight + form.weight.data > 100:
            flash('Total weign cannot be more than 100%', category='danger')
            return redirect(url_for('addMarks'))
        
        # the mark is added
        db.session.add(mark)
        db.session.commit()
        return redirect(url_for('myMarks', subject_name=form.subject.data))

    # if an input is entered in wrong format, this if statement will return the error
    if form.errors != {}:
        for error in form.errors.values():
            flash(error, category='danger')
    return render_template('addMark.html', form=form)

# the mark and weight of an added mark is editable
@app.route('/editMarks/<subject_name>', methods=['GET', 'POST'])
def editMarks(subject_name):

    # the EditMark() form from forms.py is called
    form=EditMark()
    weight = 0

    # if the form submitted the mark will be edited
    if form.validate_on_submit():
        marks = Mark.query.filter_by(subject = subject_name, user=current_user.id)

        for mark in marks:
            weight += mark.weight
            if mark.type == form.type.data:
                weight -= mark.weight
                if weight + form.weight.data > 100:
                    flash('The total weight cannot be more than 100%', category='danger')
                    return redirect(url_for('editMarks', subject_name=subject_name, id=mark.id))
                mark.mark = form.mark.data
                mark.weight = form.weight.data
                db.session.commit()
        return redirect(url_for('myMarks', subject_name=subject_name))
    return render_template('editMarks.html', form=form)

# will show you all the documents of the documents that user submitted
@app.route('/myDocuments')
def myDocuments():
    # user should be signed in to use this module
    if current_user.is_authenticated:
        notes = Document.query.filter_by(user=current_user.id)
        return render_template('myDocuments.html', notes=notes)
    else:
        return redirect(url_for('signIn'))
    
# adds a new document to document table
@app.route('/addDocuments', methods=['GET', 'POST'])
def addDocuments():

    # the AddDocument() form from forms.py is called
    form = AddDocument()

    # if the form submitted the document will be added to document table
    if form.validate_on_submit():
        note = Document(name=form.name.data, user=current_user.id)
        notes = Document.query.filter_by(user=current_user.id)

        # if a document exists with the same name it will give user an error
        for n in notes:
            if n.name == form.name.data:
                flash('document already exists', category='danger') 
                return redirect(url_for('myDocuments'))

        # document is added
        db.session.add(note)
        db.session.commit()
        return redirect(url_for('myDocuments'))

    return render_template('addDocuments.html', form=form)

# will show you all the notes in the nname document
@app.route('/myNotes/<nname>')
def myNotes(nname):
    notes = Note.query.filter_by(document=nname, owner=current_user.id)
    return render_template('myNotes.html', notes=notes, nname=nname)
    
# adds a new note to notes table
@app.route('/addNotes', methods=['GET', 'POST'])
def addNotes():

    # the AddDocument() form from forms.py is called
    form = AddNote()

    # if the form submitted the note will be added to note table
    if form.validate_on_submit():
        note = Note(name=form.name.data, document=form.document.data, owner=current_user.id)
        notes = Note.query.filter_by(document=form.document.data, owner=current_user.id)

        # if a note exists with the same name it will give user an error
        for n in notes:
            if n.name == form.name.data:
                flash('note already exists', category='danger') 
                return redirect(url_for('myNotes', nname=form.document.data))

        # note is added
        db.session.add(note)
        db.session.commit()
        return redirect(url_for('myNotes', nname=form.document.data))

    return render_template('addNotes.html', form=form)

# it will show you the document content
@app.route('/seeNotes/<nname>/<document>', methods=['GET', 'POST'])
def seeNotes(nname, document):
    documents = Document.query.filter_by(name=document, user=current_user.id)
    for d in documents:
        notes = Note.query.filter_by(document=d.name, owner=current_user.id)
        for n in notes:
            if n.name == nname:
                if n.content==None:
                    return render_template('seeNotes.html', nname=nname, content="", document=document)
                text = (n.content).split('\n')
                return render_template('seeNotes.html', nname=nname, text=text, document=document)

# it will add a new text to the current document
@app.route('/addContent/<nname>/<document>', methods=['GET', 'POST'])
def addContent(nname, document):
    form = AddContent()  
    if form.validate_on_submit():
        documents = Document.query.filter_by(name=document, user=current_user.id)
        for d in documents:
            notes = Note.query.filter_by(document=d.name, owner=current_user.id)
            for n in notes:
                if n.name == nname:
                    if n.content == None:
                        n.content = "\n"+ form.content.data
                        db.session.commit()
                    else:
                        n.content=str(n.content) + "\n" + form.content.data
                        db.session.commit()
                    return redirect(url_for('seeNotes', nname=nname, document=document))
    return render_template('addContent.html', form=form)

# it will change the password of the user
@app.route('/changePassword', methods=['GET', 'POST'])
def changePassword():
    form=ChangePassword()
    if form.validate_on_submit():
        if current_user.check_password(password=form.oldPassword.data):
            current_user.password = form.newPassword.data
            db.session.commit()
            flash('Your password is changed!', category='info')
            return render_template('index.html')
        else:
            flash('Invalid password!', category='danger')

    if form.errors != {}:
        for error in form.errors.values():
            flash(error, category='danger')
    return render_template('changePassword.html', form=form)