from flask import Flask, render_template, request, redirect, session, flash, url_for
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Booking data
booking = { "A Block": [
        {"room": "A101", "student": "24bq5a4216@vvit", "time": "10:00 AM"},
        {"room": "Lab A1", "student": "23bq1a42e8@vvit", "time": "12:00 PM"},
    ],
    "B Block": [
        {"room": "B202", "student": "23bq1a42g8@vvit", "time": "11:30 AM"}
    ],
    "C Block": [],
    "D Block": [],
    "Central Block": [],
    "New Main Block": []

}

# Predefined user credentials
valid_students = {
    "24bq5a4216@vvit": "vennela@16",
    "23bq1a42e8@vvit": "usha@8",
    "23bq1a42g8@vvit": "bhavana@8",
    "23bq1a42e1@vvit": "harika@1",
    "24bq5a4215@vvit": "yamini@15",
}

valid_admins = {
    "vennela34": "venni34",
}
# Room structure
room_data = {
    "A Block": [
        {"name": "A101", "type": "Classroom", "capacity": 30},
        {"name": "Lab A1", "type": "Lab", "capacity": 20}
    ],
    "B Block": [
        {"name": "B202", "type": "Classroom", "capacity": 25},
        {"name": "Library B", "type": "Library", "capacity": 50}
    ],
    "C Block": [
        {"name": "C301", "type": "Classroom", "capacity": 20}
    ],
    "D Block": [
        {"name": "Lab D1", "type": "Lab", "capacity": 25}
    ],
    "Central Block": [
        {"name": "Reading Room", "type": "Library", "capacity": 40}
    ],
    "New Main Block": [
        {"name": "Room N1", "type": "Classroom", "capacity": 35}
    ]
}

@app.route('/')
def home():
    return render_template('01_index.html')

@app.route('/login-student.html', methods=['GET', 'POST'])
def login_student():
    if request.method == 'POST':
        cid = request.form['college_id']
        pwd = request.form['password']
        if cid in valid_students and valid_students[cid] == pwd:
            session['user'] = cid
            session['role'] = 'student'
            return redirect('/student-dashboard')
        flash("Invalid credentials")
    return render_template('02_login-student.html')

@app.route('/login-admin.html', methods=['GET', 'POST'])
def login_admin():
    if request.method == 'POST':
        cid = request.form['college_id']
        pwd = request.form['password']
        if cid in valid_admins and valid_admins[cid] == pwd:
            session['user'] = cid
            session['role'] = 'admin'
            return redirect('/admin-dashboard')
        flash("Invalid credentials")
    return render_template('03_login-admin.html')

@app.route('/student-dashboard')
def student_dashboard():
    if session.get('role') != 'student':
        return redirect('/login-student.html')
    return render_template('04_student-dashboard.html', user=session['user'])

@app.route('/admin-dashboard')
def admin_dashboard():
    if session.get('role') != 'admin':
        return redirect('/login-admin.html')
    return render_template('05_admin-dashboard.html', user=session['user'])
@app.route('/admin-usage-reports')
def admin_usage_reports():
    if session.get('role') != 'admin':
        flash("Access denied.")
        return redirect('/login-admin.html')
    return render_template('admin_usage_reports.html', booking=booking)
@app.route('/view-options.html')
def view_options():
    return render_template('view-options.html', room_data=room_data)

@app.route('/select-place.html', methods=['GET', 'POST'])
def select_place():
    return render_template('select-places.html')

@app.route('/book-place', methods=['POST'])
def book_place():
    selected_block = request.form.get('block')
    if selected_block and selected_block in room_data:
        return redirect(url_for('available_rooms', block=selected_block))
    flash("Please select a valid block.")
    return redirect('/select-place.html')

@app.route('/available-rooms/<block>')
def available_rooms(block):
    rooms = room_data.get(block, [])
    return render_template('available_rooms.html', block=block, rooms=rooms)

@app.route('/confirm-booking', methods=['POST'])
def confirm_booking():
    block = request.form.get('block')
    room = request.form.get('room')
    duration = request.form.get('duration')
    student = session.get('user')
    time = datetime.now().strftime("%I:%M %p")

    if block and room and student:
        booking.setdefault(block, []).append({
            "room": room,
            "student": student,
            "time": time
        })

    flash('success')
    return redirect(url_for('available_rooms', block=block))

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
