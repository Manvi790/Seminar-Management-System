
from flask import Flask, request, redirect, url_for, render_template_string, session
from database import get_connection
from functools import wraps

app = Flask(__name__)
app.secret_key = "seminar_management_secret_2026"

ADMIN_USERNAME = "manvi"
ADMIN_PASSWORD = "Manvi@123"


# LOGIN REQUIRED
def login_required(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not session.get('admin'):
            return redirect(url_for('login'))
        return func(*args, **kwargs)
    return wrapper


# HOME PAGE
@app.route('/')
def home():
    return render_template_string("""
    <html>
    <head>
        <title>Seminar Management System</title>
        <style>
            body {
                font-family: Arial;
                background: #eef2f7;
                text-align: center;
                padding: 50px;
            }
            .box {
                background: white;
                padding: 35px;
                border-radius: 15px;
                max-width: 650px;
                margin: auto;
            }
            h1 { color: #263b70; }
            a {
                display: inline-block;
                background: #263b70;
                color: white;
                padding: 13px 25px;
                margin: 10px;
                text-decoration: none;
                border-radius: 6px;
            }
        </style>
    </head>
    <body>
        <div class="box">
            <h1>Seminar Management System</h1>
            <h3>ASM Polytechnic College</h3>
            <p>Welcome to Seminar Management System</p>
            <a href="/login">Admin Login</a>
            <a href="/register">Student Registration</a>
        </div>
    </body>
    </html>
    """)


# ADMIN LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['admin'] = username
            return redirect(url_for('dashboard'))

        return render_template_string("""
        <h3 style="color:red;text-align:center;">
            Invalid Username or Password!
        </h3>
        <a href="/login">Try Again</a>
        """)

    return render_template_string("""
    <html>
    <head>
        <title>Admin Login</title>
    </head>
    <body style="font-family:Arial;text-align:center;
                 background:#eef2f7;padding:50px;">
        <div style="background:white;padding:30px;
                    width:350px;margin:auto;border-radius:15px;">
            <h2>Admin Login</h2>
            <form method="POST">
                <input type="text" name="username"
                       placeholder="Admin Username" required>
                <br><br>
                <input type="password" name="password"
                       placeholder="Admin Password" required>
                <br><br>
                <button type="submit">Login</button>
            </form>
            <br>
            <a href="/">Back to Home</a>
        </div>
    </body>
    </html>
    """)



# ADMIN DASHBOARD
@app.route('/dashboard')
@login_required
def dashboard():
    return render_template_string("""
    <html>
    <head>
        <title>Admin Dashboard</title>

        <style>
            body {
                font-family: Arial;
                text-align: center;
                background: #eef2f7;
                padding: 40px;
            }

            .box {
                background: white;
                padding: 35px;
                max-width: 600px;
                margin: auto;
                border-radius: 15px;
            }

            h1 {
                color: #263b70;
            }

            a {
                display: inline-block;
                background: #263b70;
                color: white;
                padding: 13px 25px;
                margin: 10px;
                text-decoration: none;
                border-radius: 6px;
            }

            a:hover {
                background: #405da0;
            }
        </style>
    </head>

    <body>

        <div class="box">

            <h1>Admin Dashboard</h1>

            <h3>Welcome, Manvi!</h3>

            <a href="/register">Student Registration</a>

            <a href="/students">View Students</a>

            <a href="/add_seminar">Add Seminar</a>

            <a href="/seminars">View Seminars</a>

            <a href="/mark_attendance">Mark Attendance</a>
             
            <a href="/attendance">View Attendance</a>

            <br><br>

            <a href="/logout">Logout</a>

        </div>

    </body>
    </html>
    """)



# STUDENT REGISTRATION
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll']
        branch = request.form['branch']
        phone = request.form['phone']

        connection = get_connection()
        cursor = connection.cursor()

        sql = """
        INSERT INTO students (name, roll_no, branch, phone)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(sql, (name, roll, branch, phone))
        connection.commit()

        cursor.close()
        connection.close()

        return redirect(url_for('view_students'))

    return render_template_string("""
    <html>
    <head>
        <title>Student Registration</title>
    </head>
    <body style="font-family:Arial;text-align:center;
                 background:#eef2f7;padding:30px;">
        <div style="background:white;padding:30px;
                    border-radius:15px;width:350px;margin:auto;">
            <h2>Student Registration</h2>
            <form method="POST">
                <input type="text" name="name"
                       placeholder="Student Name" required>
                <br><br>
                <input type="text" name="roll"
                       placeholder="Roll Number" required>
                <br><br>
                <input type="text" name="branch"
                       placeholder="Branch" required>
                <br><br>
                <input type="tel" name="phone"
                       placeholder="Phone Number" required>
                <br><br>
                <button type="submit">Register</button>
            </form>
            <br>
            <a href="/">Back to Home</a>
        </div>
    </body>
    </html>
    """)


# VIEW STUDENTS
@app.route('/students')
@login_required
def view_students():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template_string("""
    <html>
    <head>
        <title>Student Records</title>
    </head>
    <body style="font-family:Arial;text-align:center;
                 background:#eef2f7;padding:30px;">

        <h2>Registered Students</h2>

        <table border="1" cellpadding="12"
               style="margin:auto;background:white;">
            <tr>
                <th>Student ID</th>
                <th>Name</th>
                <th>Roll Number</th>
                <th>Branch</th>
                <th>Phone</th>
            </tr>

            {% for s in students %}
            <tr>
                <td>{{ s.student_id }}</td>
                <td>{{ s.name }}</td>
                <td>{{ s.roll_no }}</td>
                <td>{{ s.branch }}</td>
                <td>{{ s.phone }}</td>
            </tr>
            {% endfor %}
        </table>

        <br>
        <a href="/dashboard">Back to Dashboard</a>
    </body>
    </html>
    """, students=students)


# ADD SEMINAR
@app.route('/add_seminar', methods=['GET', 'POST'])
@login_required
def add_seminar():

    if request.method == 'POST':
        name = request.form['seminar_name']
        date = request.form['seminar_date']
        venue = request.form['venue']

        connection = get_connection()
        cursor = connection.cursor()

        sql = """
        INSERT INTO seminars (seminar_name, seminar_date, venue)
        VALUES (%s, %s, %s)
        """

        cursor.execute(sql, (name, date, venue))
        connection.commit()

        cursor.close()
        connection.close()

        return redirect(url_for('view_seminars'))

    return render_template_string("""
    <html>
    <head>
        <title>Add Seminar</title>
    </head>
    <body style="font-family:Arial;text-align:center;
                 background:#eef2f7;padding:40px;">

        <div style="background:white;padding:30px;
                    width:350px;margin:auto;border-radius:15px;">

            <h2>Add New Seminar</h2>

            <form method="POST">
                <input type="text" name="seminar_name"
                       placeholder="Seminar Name" required>
                <br><br>

                <input type="date" name="seminar_date" required>
                <br><br>

                <input type="text" name="venue"
                       placeholder="Seminar Venue" required>
                <br><br>

                <button type="submit">Add Seminar</button>
            </form>

            <br>
            <a href="/dashboard">Back to Dashboard</a>

        </div>
    </body>
    </html>
    """)


# VIEW SEMINARS
@app.route('/seminars')
@login_required
def view_seminars():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM seminars")
    seminars = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template_string("""
    <html>
    <head>
        <title>Seminar Records</title>
    </head>

    <body style="font-family:Arial;text-align:center;
                 background:#eef2f7;padding:30px;">

        <h2>Seminar Records</h2>

        <table border="1" cellpadding="12"
               style="margin:auto;background:white;">

            <tr>
                <th>Seminar ID</th>
                <th>Seminar Name</th>
                <th>Date</th>
                <th>Venue</th>
            </tr>

            {% for s in seminars %}
            <tr>
                <td>{{ s.seminar_id }}</td>
                <td>{{ s.seminar_name }}</td>
                <td>{{ s.seminar_date }}</td>
                <td>{{ s.venue }}</td>
            </tr>
            {% endfor %}

        </table>

        <br>
        <a href="/dashboard">Back to Dashboard</a>

    </body>
    </html>
    """, seminars=seminars)

# ================= ATTENDANCE MANAGEMENT =================

@app.route('/mark_attendance', methods=['GET', 'POST'])
@login_required
def mark_attendance():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    if request.method == 'POST':
        student_id = request.form['student_id']
        seminar_id = request.form['seminar_id']
        status = request.form['status']

        cursor.execute("""
            INSERT INTO attendance (student_id, seminar_id, status)
            VALUES (%s, %s, %s)
        """, (student_id, seminar_id, status))

        connection.commit()
        cursor.close()
        connection.close()

        return redirect(url_for('view_attendance'))

    cursor.execute("SELECT student_id, name FROM students")
    students = cursor.fetchall()

    cursor.execute("SELECT * FROM seminars")
    seminars = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template_string("""
    <html>
    <head>
        <title>Mark Attendance</title>
    </head>
    <body>
        <h1>Mark Student Attendance</h1>

        <form method="POST">

            <label>Select Student:</label>
            <select name="student_id" required>
                {% for student in students %}
                <option value="{{ student.student_id }}">
                    {{ student.name }}
                </option>
                {% endfor %}
            </select>
            <br><br>

            <label>Select Seminar:</label>
            <select name="seminar_id" required>
                {% for seminar in seminars %}
                <option value="{{ seminar.seminar_id }}">
                    {{ seminar.seminar_name }}
                </option>
                {% endfor %}
            </select>
            <br><br>

            <label>Attendance:</label>
            <select name="status" required>
                <option value="Present">Present</option>
                <option value="Absent">Absent</option>
            </select>
            <br><br>

            <button type="submit">Save Attendance</button>

        </form>

        <br>
        <a href="/dashboard">Back to Dashboard</a>

    </body>
    </html>
    """, students=students, seminars=seminars)


@app.route('/attendance')
@login_required
def view_attendance():

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT attendance.*, students.name, seminars.seminar_name
        FROM attendance
        JOIN students
        ON attendance.student_id = students.student_id
        JOIN seminars
        ON attendance.seminar_id = seminars.seminar_id
    """)

    records = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template_string("""
    <html>
    <head>
        <title>Attendance Records</title>
    </head>
    <body>

        <h1>Attendance Records</h1>

        <table border="1" cellpadding="10">
            <tr>
                <th>Student Name</th>
                <th>Seminar Name</th>
                <th>Status</th>
            </tr>

            {% for row in records %}
            <tr>
                <td>{{ row.name }}</td>
                <td>{{ row.seminar_name }}</td>
                <td>{{ row.status }}</td>
            </tr>
            {% endfor %}

        </table>

        <br>
        <a href="/dashboard">Back to Dashboard</a>

    </body>
    </html>
    """, records=records)

# ================= END ATTENDANCE =================
# LOGOUT
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)


