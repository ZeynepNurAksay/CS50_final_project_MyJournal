# MyJournal
**A virtual student journal to track tasks, marks, and notes in one place.**

#### Video Demo:  [Watch Here](https://youtu.be/uZq3RIWDuSo)

#### Technologies:
- Python 3.9
- Flask 2.0.2
- Flask-Bcrypt 0.7.1
- Flask-Login 0.5.0
- Flask-Mail 0.9.1
- Flask-SQLAlchemy 2.5.1
- Flask-WTF 1.0.0
- Jinja2 3.0.3
- SQLAlchemy 1.4.27
- WTForms 3.0.0
- HTML5 / CSS3
- Visual Studio Code

#### Project Structure

- **static/**  
  - css/styles.css – Styles for HTML pages  
  - images/ – Contains 5 images  

- **templates/**  
  - base.html – Base layout  
  - index.html – Home page with 3 main modules  
  - register.html – Registration form  
  - signIn.html – Sign-in form  
  - seeNotes.html – View notes  
  - changePassword.html – Change user password  
  - editMarks.html – Edit marks and weights  
  - add*.html – Forms to add data to database  
  - my*.html – Views for data entered  

- **project/**  
  - __init__.py – Package initialization  
  - form.py – Flask form classes  
  - mixins.py – Extra class properties/methods  
  - models.py – SQLAlchemy models  
  - routes.py – Route definitions  
  - project.db – SQLite database  

- **run.py** – Entry point to start the web app



#### Features That Need Improvement
- Notes pages (MyDocs module) are not editable; ideally they should behave like a word document. PDF and image uploads are not supported.  
- Countdown display (MyTasks module) is static; a live countdown would improve the UX.


#### Setup
# 1. Navigate to the project folder
cd project

# 2. Activate the virtual environment

# macOS / Linux
source env/bin/activate

# Windows (PowerShell)
# .\env\Scripts\Activate.ps1

# 3. Install required Python packages
pip install flask==2.0.2
pip install flask-sqlalchemy==2.5.1
pip install flask-bcrypt==0.7.1
pip install flask-login==0.5.0
pip install flask-mail==0.9.1
pip install flask-wtf==1.0.0
pip install wtforms==3.0.0
pip install Jinja2==3.0.3
pip install SQLAlchemy==1.4.27

# 4. Initialize the database
python -c "from project.models import db; db.create_all()"

# 5. Run the application
python run.py

# 6. Open the browser at:
# http://127.0.0.1:5000


#### Sources
The user authentication feature and SQLAlchemy is inspired by 'Flask Course - Python Web 
Application Development' tutorial by Jim [freeCodeCamp.org](https://www.youtube.com/watch?v=Qr4QMBUPxWo)

The sending an email in flask feature is inspired by 'Using Flask-Mail to Send Emails in Flask' tutorial by [Pretty Printed](https://www.youtube.com/watch?v=48Eb8JuFuUI)
