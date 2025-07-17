from flask import Flask, request, redirect, url_for, render_template_string
from datetime import datetime

app = Flask(__name__)

subscribers = []


nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/subscribe">📰 Subscribe to Newsletter</a></li>
        <li><a href="/thanks/John">✅ Sample Thank You Page</a></li>
        <li><a href="/subscribers?month=July">📅 View July Subscribers</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('subscribe'))

@app.route('/subscribe', methods=['GET', 'POST'])
def subscribe():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        month = datetime.now().strftime('%B')
        subscribers.append({'name': name, 'email': email, 'month': month})
        return redirect(url_for('thank_you', name=name))
    
    return render_template_string(f"""
        <h2>📩 Newsletter Subscription</h2>
        <form method="POST">
            Name: <input type="text" name="name" required><br><br>
            Email: <input type="email" name="email" required><br><br>
            <button type="submit">Subscribe</button>
        </form>
        {nav_links}
    """)

@app.route('/thanks/<name>')
def thank_you(name):
    return render_template_string(f"""
        <h2>✅ Thank You, {name}!</h2>
        <p>You’ve successfully subscribed to our newsletter.</p>
        {nav_links}
    """)

@app.route('/subscribers')
def view_subscribers():
    month = request.args.get('month')
    if month:
        filtered = [s for s in subscribers if s['month'].lower() == month.lower()]
        result = "<ul>" + "".join([f"<li>{s['name']} ({s['email']})</li>" for s in filtered]) + "</ul>" if filtered else "<p>No subscribers found.</p>"
    else:
        result = "<p>Please specify a month using ?month=July</p>"

    return render_template_string(f"""
        <h2>📅 Subscribers for {month}</h2>
        {result}
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
