from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

complaints = []


nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/complaint">📝 Submit a Complaint</a></li>
        <li><a href="/complaint-status/Alice">📋 View Sample Complaint Status</a></li>
        <li><a href="/complaints?urgency=high">🚨 View Urgent Complaints</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('complaint_form'))

@app.route('/complaint', methods=['GET'])
def complaint_form():
    return render_template_string(f"""
        <h2>📣 Customer Complaint Portal</h2>
        <form method="POST" action="/complaint-submit">
            Name: <input type="text" name="name" required><br><br>
            Issue: <input type="text" name="issue" required><br><br>
            Urgency:
            <select name="urgency" required>
                <option value="low">Low</option>
                <option value="medium">Medium</option>
                <option value="high">High</option>
            </select><br><br>
            <button type="submit">Submit Complaint</button>
        </form>
        {nav_links}
    """)

@app.route('/complaint-submit', methods=['POST'])
def complaint_submit():
    name = request.form.get('name')
    issue = request.form.get('issue')
    urgency = request.form.get('urgency')
    complaints.append({'name': name, 'issue': issue, 'urgency': urgency})
    return redirect(url_for('complaint_status', name=name))

@app.route('/complaint-status/<name>')
def complaint_status(name):
    complaint = next((c for c in complaints if c['name'].lower() == name.lower()), None)
    if complaint:
        msg = f"{complaint['name']}'s complaint recorded: {complaint['issue']} (Urgency: {complaint['urgency'].title()})"
    else:
        msg = "Complaint not found."
    return render_template_string(f"""
        <h2>📋 Complaint Status</h2>
        <p>{msg}</p>
        {nav_links}
    """)

@app.route('/complaints')
def view_complaints():
    urgency = request.args.get('urgency')
    filtered = [c for c in complaints if c['urgency'] == urgency] if urgency else complaints
    if filtered:
        items = "<ul>" + "".join([f"<li>{c['name']}: {c['issue']} ({c['urgency'].title()})</li>" for c in filtered]) + "</ul>"
    else:
        items = "<p>No complaints found for this urgency level.</p>"

    return render_template_string(f"""
        <h2>📂 Complaints - Urgency: {urgency.title() if urgency else 'All'}</h2>
        {items}
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
