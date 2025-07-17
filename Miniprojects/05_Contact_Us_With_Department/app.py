from flask import Flask, request, redirect, url_for, render_template_string, flash, get_flashed_messages

app = Flask(__name__)
app.secret_key = 'secret'  

submissions = []


nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/contact">📨 Contact Form</a></li>
        <li><a href="/contact/HR">🏢 HR Department Page</a></li>
        <li><a href="/submit?source=homepage">🧭 Test Query Param (/submit?source=homepage)</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('contact'))

@app.route('/contact')
def contact():
    messages = get_flashed_messages()
    flash_message = f"<p style='color:green;'>{messages[0]}</p>" if messages else ""
    return render_template_string(f"""
        <h2>📬 Contact Us</h2>
        {flash_message}
        <form method="POST" action="/submit?source=contact_page">
            Name: <input type="text" name="name"><br>
            Email: <input type="email" name="email"><br>
            Department: 
            <select name="department">
                <option value="Sales">Sales</option>
                <option value="Support">Support</option>
                <option value="HR">HR</option>
            </select><br>
            Message: <textarea name="message"></textarea><br>
            <button type="submit">Send</button>
        </form>
        {nav_links}
    """)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    email = request.form.get('email')
    department = request.form.get('department')
    message = request.form.get('message')
    source = request.args.get('source')
    submissions.append({'name': name, 'email': email, 'department': department, 'message': message, 'source': source})
    flash("✅ Your message has been submitted!")
    return redirect("/contact/thank-you")

@app.route('/contact/thank-you')
def thank_you():
    return render_template_string(f"""
        <h2>🎉 Thank You!</h2>
        <p>We have received your message.</p>
        {nav_links}
    """)

@app.route('/contact/<department>')
def department_page(department):
    return render_template_string(f"""
        <h2>🏢 {department} Department</h2>
        <p>Welcome to the {department} department's page.</p>
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
