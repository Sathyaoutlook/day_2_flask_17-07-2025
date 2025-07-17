from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)
applications = []


nav_links = '''
    <hr>
    <h3>🔗 Test the Pages</h3>
    <ul>
        <li><a href="/apply">📝 Apply for a Job</a></li>
        <li><a href="/application-status">✅ Application Status</a></li>
        <li><a href="/applications">📋 View All Applications</a></li>
        <li><a href="/applications?position=Python">🔍 Filter by Position (?position=Python)</a></li>
        <li><a href="/applicant/John">👤 Applicant: John</a></li>
    </ul>
'''

@app.route('/')
def home():
    return redirect(url_for('apply_page'))

@app.route('/apply')
def apply_page():
    return render_template_string(f"""
        <h2>Job Application Form</h2>
        <form method="POST" action="/submit-application">
            Name: <input type="text" name="name"><br>
            Email: <input type="email" name="email"><br>
            Position: <input type="text" name="position"><br>
            <button type="submit">Apply</button>
        </form>
        <p><a href="/applications">📄 View All Applications</a></p>
        {nav_links}
    """)

@app.route('/submit-application', methods=['POST'])
def submit_application():
    name = request.form.get('name')
    email = request.form.get('email')
    position = request.form.get('position')
    applications.append({'name': name, 'email': email, 'position': position})
    return redirect('/application-status')

@app.route('/application-status')
def application_status():
    return render_template_string(f"""
        <h2>Application Submitted!</h2>
        <p>Thank you for applying. We’ll be in touch.</p>
        {nav_links}
    """)

@app.route('/applications')
def view_applications():
    position = request.args.get('position')
    if position:
        filtered = [a for a in applications if a['position'].lower() == position.lower()]
    else:
        filtered = applications
    html = '<h2>Applications</h2><ul>'
    for a in filtered:
        html += f"<li><b>{a['name']}</b> - {a['position']}</li>"
    html += '</ul>' + nav_links
    return html

@app.route('/applicant/<name>')
def applicant_detail(name):
    matches = [a for a in applications if a['name'].lower() == name.lower()]
    html = f"<h2>Applications from {name}</h2><ul>"
    for a in matches:
        html += f"<li>Email: {a['email']}, Position: {a['position']}</li>"
    html += '</ul>' + nav_links
    return html

if __name__ == '__main__':
    app.run(debug=True)
