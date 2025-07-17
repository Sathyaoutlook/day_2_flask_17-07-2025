from flask import Flask, request, redirect, url_for, render_template_string


app = Flask(__name__)
feedbacks = []


home_links = '''
    <hr>
    <h3>🔗 Test the Pages</h3>
    <ul>
        <li><a href="/feedback-form">📝 Submit Feedback</a></li>
        <li><a href="/thank-you">✅ Thank You Page</a></li>
        <li><a href="/feedbacks">📋 View All Feedbacks</a></li>
        <li><a href="/feedbacks?user=John">🔍 Filter Feedback by User (?user=John)</a></li>
        <li><a href="/user/John">👤 Feedback for User: John</a></li>
    </ul>
'''
@app.route('/')
def home():
    return redirect(url_for('feedback_form'))

@app.route('/feedback-form')
def feedback_form():
    return render_template_string(f"""
        <h2>Customer Feedback Form</h2>
        <form method="POST" action="/submit-feedback">
            Name: <input type="text" name="name"><br>
            Email: <input type="email" name="email"><br>
            Message:<br>
            <textarea name="message"></textarea><br>
            <button type="submit">Submit</button>
        </form>
        {home_links}
    """)

@app.route('/submit-feedback', methods=['POST'])
def submit_feedback():
    name = request.form.get('name')
    email = request.form.get('email')
    message = request.form.get('message')
    feedbacks.append({'name': name, 'email': email, 'message': message})
    return redirect('/thank-you')

@app.route('/thank-you')
def thank_you():
    return render_template_string(f"""
        <h2>Thank You!</h2>
        <p>Your feedback has been submitted.</p>
        {home_links}
    """)

@app.route('/feedbacks')
def view_feedbacks():
    user = request.args.get('user')
    if user:
        result = [f for f in feedbacks if f['name'].lower() == user.lower()]
    else:
        result = feedbacks
    html = '<h2>Feedbacks</h2><ul>'
    for f in result:
        html += f"<li><b>{f['name']}</b>: {f['message']}</li>"
    html += '</ul>' + home_links
    return html

@app.route('/user/<username>')
def user_feedback(username):
    result = [f for f in feedbacks if f['name'].lower() == username.lower()]
    html = f'<h2>Feedback from {username}</h2><ul>'
    for f in result:
        html += f"<li>{f['message']}</li>"
    html += '</ul>' + home_links
    return html

if __name__ == '__main__':
    app.run(debug=True)
