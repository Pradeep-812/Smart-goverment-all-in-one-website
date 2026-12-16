from flask import Flask, render_template, request, jsonify, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
import os
app = Flask(__name__)
app.secret_key = "super-secret-key"

# ================= DATABASE =================
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'uploads'

db = SQLAlchemy(app)

# ================= MODEL =================
class MainUser(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    first_name = db.Column(db.String(200))
    last_name = db.Column(db.String(200))
    dob = db.Column(db.String(50))
    age = db.Column(db.String(10))
    gender = db.Column(db.String(20))
    mobile = db.Column(db.String(20))
    email = db.Column(db.String(200))
    occupation = db.Column(db.String(200))
    father = db.Column(db.String(200))
    mother = db.Column(db.String(200))
    parent_occupation = db.Column(db.String(200))
    category = db.Column(db.String(100))

    aadhar_no = db.Column(db.String(50))
    pan_no = db.Column(db.String(50))
    voter_no = db.Column(db.String(50))
    community_no = db.Column(db.String(50))
    income_no = db.Column(db.String(50))

    state = db.Column(db.String(100))
    district = db.Column(db.String(100))
    city = db.Column(db.String(100))
    pincode = db.Column(db.String(20))

    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))

    photo = db.Column(db.String(200))
    aadhar_file = db.Column(db.String(200))
    pan_file = db.Column(db.String(200))
    voter_file = db.Column(db.String(200))
    community_file = db.Column(db.String(200))
    income_file = db.Column(db.String(200))
    sign_file = db.Column(db.String(200))

class StudentUser(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    first_name = db.Column(db.String(200))
    last_name = db.Column(db.String(200))
    dob = db.Column(db.String(50))
    age = db.Column(db.String(10))
    gender = db.Column(db.String(20))
    mobile = db.Column(db.String(20))
    email = db.Column(db.String(200))

    tenth_roll = db.Column(db.String(50))
    twelfth_roll = db.Column(db.String(50))
    community_no = db.Column(db.String(50))
    income_no = db.Column(db.String(50))
    birth_no = db.Column(db.String(50))

    state = db.Column(db.String(100))
    district = db.Column(db.String(100))
    city = db.Column(db.String(100))
    pincode = db.Column(db.String(20))

    username = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(100))

    photo = db.Column(db.String(200))
    aadhar_file = db.Column(db.String(200))
    tenth_file = db.Column(db.String(200))
    twelfth_file = db.Column(db.String(200))
    community_file = db.Column(db.String(200))
    income_file = db.Column(db.String(200))
    birth_file = db.Column(db.String(200))
    sign_file = db.Column(db.String(200))


with app.app_context():
    db.create_all()

# ================= FILE SAVE =================
def save_file(file, username, folder):
    if file and file.filename:
        filename = secure_filename(file.filename)
        path = os.path.join(app.config['UPLOAD_FOLDER'], username, folder)
        os.makedirs(path, exist_ok=True)
        file.save(os.path.join(path, filename))
        return filename
    return None

# ================= ROUTES =================
@app.route('/')
def home():
    return render_template("Home_page.html", username=session.get('user'))

@app.route('/login')
def login_page():
    return render_template("loginpage.html")

@app.route('/register-page')
def register_page():
    return render_template("main_regi.html")

@app.route('/student')
def student_page():
    return render_template("student_regi.html")

@app.route('/about')
def about_page():
    return render_template("about.html")

@app.route('/women')
def women_page():
    if 'user' not in session:
        return redirect(url_for('login_page'))
    return render_template("women_page.html", username=session['user'])

@app.route("/agri")
def agri():
    if 'user' not in session:
        return redirect(url_for('login_page'))
    return render_template("agri.html", username=session['user'])

@app.route("/education")
def education():
    if 'user' not in session:
        return redirect(url_for('login_page'))
    return render_template("education_page.html", username=session['user'])

@app.route("/entrepreneurs")
def entrepreneurs():
    if 'user' not in session:
        return redirect(url_for('login_page'))
    return render_template("entrepreneurs.html", username=session['user'])

@app.route("/old_age")
def old_age():
    if 'user' not in session:
        return redirect(url_for('login_page'))
    return render_template("old_age.html", username=session['user'])

@app.route("/help")
def Help():
    if 'user' not in session:
        return redirect(url_for('login_page'))
    return render_template("Help.html", username=session['user'])

@app.route("/general")
def General():
    if 'user' not in session:
        return redirect(url_for('login_page'))
    return render_template("General.html", username=session['user'])

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))
@app.context_processor
def inject_user():
    return dict(username=session.get('user'))
# ================= GENERAL REGISTER =================
@app.route('/register', methods=['POST'])
def register():
    username = (request.form.get('username') or '').strip()
    if not username:
        return "Username is required ❌ <a href='/register-page'>Try again</a>", 400

    if MainUser.query.filter_by(username=username).first():
        return "Username already exists ❌ <a href='/register-page'>Try again</a>"

    safe_user = secure_filename(username) or 'user'

    user = MainUser(
        first_name=request.form.get('firstName'),
        last_name=request.form.get('lastName'),
        dob=request.form.get('dob'),
        age=request.form.get('age'),
        gender=request.form.get('gender'),
        mobile=request.form.get('mobile'),
        email=request.form.get('email'),
        occupation=request.form.get('occupation'),
        father=request.form.get('father'),
        mother=request.form.get('mother'),
        parent_occupation=request.form.get('parentOccupation'),
        category=request.form.get('category'),

        aadhar_no=request.form.get('aadhar'),
        pan_no=request.form.get('pan'),
        voter_no=request.form.get('voter'),
        community_no=request.form.get('community_no'),
        income_no=request.form.get('income_no'),

        state=request.form.get('state'),
        district=request.form.get('district'),
        city=request.form.get('city'),
        pincode=request.form.get('pincode'),

        username=username,
        password=request.form.get('password'),

        photo=save_file(request.files.get('photo'), safe_user, "photo"),
        aadhar_file=save_file(request.files.get('aadhar_file'), safe_user, "aadhar"),
        pan_file=save_file(request.files.get('pan_file'), safe_user, "pan"),
        voter_file=save_file(request.files.get('voter_file'), safe_user, "voter"),
        community_file=save_file(request.files.get('community_file'), safe_user, "community"),
        income_file=save_file(request.files.get('income_file'), safe_user, "income"),
        sign_file=save_file(request.files.get('sign_file'), safe_user, "signature")
    )

    db.session.add(user)
    db.session.commit()
    return "Registered successfully ✅ <a href='/login'>Go to login</a>"

# ================= STUDENT REGISTER =================
@app.route('/register/student', methods=['POST'])
def register_student():
    username = (request.form.get('username') or '').strip()
    if not username:
        return "Username is required ❌ <a href='/student'>Try again</a>", 400

    if StudentUser.query.filter_by(username=username).first():
        return "Username already exists ❌ <a href='/student'>Try again</a>"

    safe_user = secure_filename(username) or 'student'

    student = StudentUser(
        first_name=request.form.get('firstName'),
        last_name=request.form.get('lastName'),
        dob=request.form.get('dob'),
        age=request.form.get('age'),
        gender=request.form.get('gender'),
        mobile=request.form.get('mobile'),
        email=request.form.get('email'),

        tenth_roll=request.form.get('tenth_roll'),
        twelfth_roll=request.form.get('twelfth_roll'),
        community_no=request.form.get('community_no'),
        income_no=request.form.get('income_no'),
        birth_no=request.form.get('birth_no'),

        state=request.form.get('state'),
        district=request.form.get('district'),
        city=request.form.get('city'),
        pincode=request.form.get('pincode'),

        username=username,
        password=request.form.get('password'),

        photo=save_file(request.files.get('photo'), safe_user, "photo"),
        aadhar_file=save_file(request.files.get('aadhar_file'), safe_user, "aadhar"),
        tenth_file=save_file(request.files.get('tenth_file'), safe_user, "tenth"),
        twelfth_file=save_file(request.files.get('twelfth_file'), safe_user, "twelfth"),
        community_file=save_file(request.files.get('community_file'), safe_user, "community"),
        income_file=save_file(request.files.get('income_file'), safe_user, "income"),
        birth_file=save_file(request.files.get('birth_file'), safe_user, "birth"),
        sign_file=save_file(request.files.get('sign_file'), safe_user, "signature")
    )

    db.session.add(student)
    db.session.commit()
    return "Student registered successfully ✅ <a href='/login'>Go to login</a>"

# ================= LOGIN API =================
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")

    user = MainUser.query.filter_by(username=username, password=password).first()
    user_type = "main"

    if not user:
        user = StudentUser.query.filter_by(username=username, password=password).first()
        user_type = "student"

    if not user:
        return jsonify({"message": "Invalid username or password"}), 400

    # ✅ SET SESSION
    session['user'] = user.username
    session['user_type'] = user_type

    return jsonify({
        "message": "Login successful",
        "user_type": user_type,
        "username": user.username
    })

# ================= RUN =================
if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)
