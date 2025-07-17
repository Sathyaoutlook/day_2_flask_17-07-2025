from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

donations = []

nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/donate">💰 Make a Donation</a></li>
        <li><a href="/donations?purpose=education">🎓 Filter by Purpose: Education</a></li>
        <li><a href="/thank-donor/Sathya">🙏 Sample Thank You</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('donate'))

@app.route('/donate', methods=['GET'])
def donate():
    return render_template_string(f"""
        <h2>💝 Donation Form</h2>
        <form action="/donate-confirm" method="POST">
            Name: <input type="text" name="name" required><br><br>
            Amount: <input type="number" name="amount" required><br><br>
            Purpose:
            <select name="purpose" required>
                <option value="education">Education</option>
                <option value="health">Health</option>
                <option value="food">Food</option>
            </select><br><br>
            <button type="submit">Donate</button>
        </form>
        {nav_links}
    """)

@app.route('/donate-confirm', methods=['POST'])
def donate_confirm():
    name = request.form.get('name')
    amount = request.form.get('amount')
    purpose = request.form.get('purpose')
    donations.append({'name': name, 'amount': amount, 'purpose': purpose})
    return redirect(url_for('thank_donor', name=name))

@app.route('/thank-donor/<name>')
def thank_donor(name):
    return render_template_string(f"""
        <h2>🙏 Thank You, {name}!</h2>
        <p>Your donation is appreciated.</p>
        {nav_links}
    """)

@app.route('/donations')
def donation_list():
    purpose = request.args.get('purpose')
    filtered = [d for d in donations if d['purpose'] == purpose] if purpose else donations
    if filtered:
        items = "<ul>" + "".join([f"<li>{d['name']} donated ${d['amount']} for {d['purpose']}</li>" for d in filtered]) + "</ul>"
    else:
        items = "<p>No donations found.</p>"

    return render_template_string(f"""
        <h2>📋 Donations for Purpose: {purpose or 'All'}</h2>
        {items}
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
