from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

mood_logs = []

nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/log-mood">📝 Log Your Mood</a></li>
        <li><a href="/logs?mood=happy">😊 View 'Happy' Logs</a></li>
        <li><a href="/thank-you/Alex">🎉 Sample Thank You</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('log_mood'))

@app.route('/log-mood', methods=['GET', 'POST'])
def log_mood():
    if request.method == 'POST':
        name = request.form.get('name')
        mood = request.form.get('mood')
        reason = request.form.get('reason')
        mood_logs.append({'name': name, 'mood': mood, 'reason': reason})
        return redirect(url_for('thank_you', name=name))
    return render_template_string(f"""
        <h2>📝 Daily Mood Logger</h2>
        <form method="POST">
            Name: <input type="text" name="name" required><br>
            Mood: 
            <select name="mood">
                <option>happy</option>
                <option>sad</option>
                <option>excited</option>
                <option>angry</option>
            </select><br>
            Reason: <input type="text" name="reason"><br>
            <button type="submit">Log Mood</button>
        </form>
        {nav_links}
    """)

@app.route('/mood-result')
def mood_result():
    return render_template_string(f"""
        <h2>🎯 Mood Logged</h2>
        <p>Your mood has been recorded successfully.</p>
        {nav_links}
    """)

@app.route('/logs')
def logs():
    mood_filter = request.args.get('mood', '').lower()
    filtered = [log for log in mood_logs if log['mood'].lower() == mood_filter] if mood_filter else mood_logs

    rows = ''.join(
        f"<li>{log['name']} felt <strong>{log['mood']}</strong> – {log['reason']}</li>"
        for log in filtered
    ) or "<li>No entries found.</li>"

    return render_template_string(f"""
        <h2>📋 Mood Logs</h2>
        <ul>{rows}</ul>
        {nav_links}
    """)

@app.route('/thank-you/<name>')
def thank_you(name):
    return render_template_string(f"""
        <h2>🎉 Thank You, {name}!</h2>
        <p>Your mood has been logged.</p>
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
