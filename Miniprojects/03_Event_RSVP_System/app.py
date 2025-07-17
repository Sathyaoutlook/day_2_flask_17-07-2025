from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)
guests = []


nav_links = '''
    <hr>
    <h3>🔗 Test the Pages</h3>
    <ul>
        <li><a href="/rsvp">📝 RSVP Form</a></li>
        <li><a href="/thank-you/John">✅ Thank John</a></li>
        <li><a href="/guests">📋 View All Guests</a></li>
        <li><a href="/guests?attending=yes">✅ View Attendees Only</a></li>
    </ul>
'''

@app.route('/')
def home():
    return redirect(url_for('rsvp_form'))

@app.route('/rsvp')
def rsvp_form():
    return render_template_string(f"""
        <h2>Event RSVP</h2>
        <form method="POST" action="/rsvp-confirm">
            Name: <input type="text" name="name"><br>
            Email: <input type="email" name="email"><br>
            Attending? 
            <select name="attending">
                <option value="yes">Yes</option>
                <option value="no">No</option>
            </select><br>
            <button type="submit">Submit RSVP</button>
        </form>
        <p><a href="/guests">📄 View All RSVPs</a></p>
        {nav_links}
    """)

@app.route('/rsvp-confirm', methods=['POST'])
def rsvp_confirm():
    name = request.form.get('name')
    email = request.form.get('email')
    attending = request.form.get('attending')
    guests.append({'name': name, 'email': email, 'attending': attending})
    return redirect(url_for('thank_you_guest', name=name))

@app.route('/thank-you/<name>')
def thank_you_guest(name):
    return render_template_string(f"""
        <h2>Thank You, {name}!</h2>
        <p>We've received your RSVP.</p>
        {nav_links}
    """)

@app.route('/guests')
def list_guests():
    attending = request.args.get('attending')
    if attending:
        filtered = [g for g in guests if g['attending'].lower() == attending.lower()]
    else:
        filtered = guests
    html = "<h2>Guest List</h2><ul>"
    for g in filtered:
        html += f"<li><b>{g['name']}</b> - Attending: {g['attending']}</li>"
    html += "</ul>" + nav_links
    return html

if __name__ == '__main__':
    app.run(debug=True)
