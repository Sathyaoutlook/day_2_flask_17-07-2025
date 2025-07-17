from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

courses = [
    {"code": "CS101", "name": "Intro to CS", "dept": "CS"},
    {"code": "CS201", "name": "Data Structures", "dept": "CS"},
    {"code": "MATH101", "name": "Calculus I", "dept": "Math"},
    {"code": "PHY101", "name": "Physics Basics", "dept": "Physics"},
]

registrations = []

nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/courses">📚 Browse Courses</a></li>
        <li><a href="/courses?dept=CS">🔍 Filter CS Courses</a></li>
        <li><a href="/register">📝 Register for Course</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('course_list'))

@app.route('/courses')
def course_list():
    dept = request.args.get('dept')
    if dept:
        filtered = [c for c in courses if c["dept"].lower() == dept.lower()]
    else:
        filtered = courses
    course_html = "".join([f"<li>{c['code']} - {c['name']} ({c['dept']})</li>" for c in filtered])
    return render_template_string(f"""
        <h2>📘 Course Catalog</h2>
        <ul>{course_html}</ul>
        {nav_links}
    """)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get("name")
        code = request.form.get("code")
        registrations.append({'name': name, 'course_code': code})
        return redirect(url_for('confirm_registration', name=name))
    return render_template_string(f"""
        <h2>📝 Course Registration</h2>
        <form method="POST">
            Student Name: <input type="text" name="name"><br>
            Course Code: <input type="text" name="code"><br>
            <button type="submit">Register</button>
        </form>
        {nav_links}
    """)

@app.route('/confirm-registration/<name>')
def confirm_registration(name):
    return render_template_string(f"""
        <h2>✅ Registration Confirmed</h2>
        <p>Thanks, {name}, you have been registered!</p>
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
