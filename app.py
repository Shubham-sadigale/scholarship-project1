from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "secret123"

# ------------------ DB CONNECTION ------------------
def get_db():
    return sqlite3.connect("database.db")

# ------------------ HOME ------------------
@app.route('/')
def home():
    return redirect('/login')

# ------------------ LOGIN ------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM registration WHERE email=? AND password=?",
            (email, password)
        )
        user = cursor.fetchone()
        conn.close()

        if user:
            session['student_id'] = user[0]
            return redirect('/index')
        else:
            return "<script>alert('Invalid Email or Password'); window.location='/login';</script>"

    return render_template('login.html')

# ------------------ INDEX ------------------
@app.route('/index')
def index():
    if 'student_id' not in session:
        return redirect('/login')
    return render_template('index.html')

# ------------------ REGISTER ------------------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        mobileno = request.form['mobileno']
        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            return "<script>alert('Passwords do not match'); window.location='/register';</script>"

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO registration(name,email,mobileno,password) VALUES(?,?,?,?)",
            (name, email, mobileno, password)
        )
        conn.commit()
        conn.close()

        return "<script>alert('Registration Successful'); window.location='/login';</script>"

    return render_template('register.html')

# ------------------ APPLY ------------------
@app.route('/apply', methods=['GET', 'POST'])
def apply():
    if 'student_id' not in session:
        return redirect('/login')

    if request.method == 'POST':
        data = request.form

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO applications
            (student_id,name,email,mobile,dob,gender,course,college,income,category)
            VALUES(?,?,?,?,?,?,?,?,?,?)
        """, (
            session['student_id'],
            data['name'],
            data['email'],
            data['mobile'],
            data['dob'],
            data['gender'],
            data['course'],
            data['college'],
            data['income'],
            data['category']
        ))
        conn.commit()
        conn.close()

        return "<script>alert('Application Submitted Successfully'); window.location='/index';</script>"

    return render_template('application.html')

# ------------------ ABOUT ------------------
@app.route('/about')
def about():
    return render_template('about.html')

# ------------------ CONTACT ------------------
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        return "<script>alert('Message Sent Successfully'); window.location='/contact';</script>"
    return render_template('contact.html')

# ------------------ SCHEMA ------------------
@app.route('/schema')
def schema():
    return render_template('schema.html')

# ------------------ ADMIN LOGIN ------------------
@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM admin WHERE username=? AND password=?",
            (username, password)
        )
        admin_data = cursor.fetchone()
        conn.close()

        if admin_data:
            session['admin'] = admin_data[1]
            return redirect('/dashboard')
        else:
            return "<script>alert('Invalid Admin Login'); window.location='/admin';</script>"

    return render_template('admin_login.html')

# ------------------ ADMIN DASHBOARD ------------------
@app.route('/dashboard')
def dashboard():
    if 'admin' not in session:
        return redirect('/admin')

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM applications")
    data = cursor.fetchall()
    conn.close()

    return render_template('admin_dashboard.html', applications=data)

# ------------------ LOGOUT ------------------
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

# ------------------ RUN ------------------
if __name__ == "__main__":
    app.run(debug=True)