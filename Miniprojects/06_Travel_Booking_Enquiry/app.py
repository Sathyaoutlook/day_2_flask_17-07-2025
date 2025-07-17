from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

bookings = []


nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/booking">🧳 Book a Trip</a></li>
        <li><a href="/booking/confirm/John">✅ Confirm Page Sample</a></li>
        <li><a href="/deals?destination=paris">🔥 Travel Deals (Paris)</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('booking'))

@app.route('/booking', methods=['GET', 'POST'])
def booking():
    if request.method == 'POST':
        name = request.form.get('name')
        destination = request.form.get('destination')
        date = request.form.get('date')
        bookings.append({'name': name, 'destination': destination, 'date': date})
        return redirect(url_for('confirm_booking', name=name))
    return render_template_string(f"""
        <h2>✈️ Travel Booking Form</h2>
        <form method="POST">
            Name: <input type="text" name="name"><br>
            Destination: <input type="text" name="destination"><br>
            Travel Date: <input type="date" name="date"><br>
            <button type="submit">Submit Booking</button>
        </form>
        {nav_links}
    """)

@app.route('/booking/confirm/<name>')
def confirm_booking(name):
    return render_template_string(f"""
        <h2>✅ Booking Confirmed</h2>
        <p>Thanks, {name}! Your booking is confirmed.</p>
        {nav_links}
    """)

@app.route('/deals')
def travel_deals():
    dest = request.args.get('destination', 'anywhere')
    return render_template_string(f"""
        <h2>🔥 Deals for {dest.title()}</h2>
        <p>Special discounts available for {dest.title()}!</p>
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
