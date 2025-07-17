from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

greetings = []

nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/greet">💬 Greet with Query Params</a></li>
        <li><a href="/custom-greet/Arivu">🌟 Custom Greet (Dynamic)</a></li>
        <li><a href="/submit-greet">📝 Submit Greeting Form</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('greet'))

@app.route('/greet')
def greet():
    name = request.args.get('name')
    time = request.args.get('time')

    if name and time:
        message = f"Good {time}, {name}!"
    else:
        message = "Please provide name and time in query. Example: /greet?name=Arivu&time=morning"

    return render_template_string(f"""
        <h2>💬 Greeting Page</h2>
        <p>{message}</p>
        {nav_links}
    """)

@app.route('/custom-greet/<name>')
def custom_greet(name):
    return render_template_string(f"""
        <h2>🌟 Hello, {name}! Welcome to the Greeting Generator.</h2>
        {nav_links}
    """)

@app.route('/submit-greet', methods=['GET', 'POST'])
def submit_greet():
    if request.method == 'POST':
        name = request.form.get('name')
        time = request.form.get('time')
        greetings.append({'name': name, 'time': time})
        return redirect(url_for('greet_result'))
    
    return render_template_string(f"""
        <h2>📝 Greeting Form</h2>
        <form method="POST">
            Name: <input type="text" name="name" required><br><br>
            Time of Day: 
            <select name="time" required>
                <option value="morning">Morning</option>
                <option value="afternoon">Afternoon</option>
                <option value="evening">Evening</option>
            </select><br><br>
            <button type="submit">Generate Greeting</button>
        </form>
        {nav_links}
    """)

@app.route('/greet-result')
def greet_result():
    if not greetings:
        return render_template_string("<p>No greeting submitted.</p>" + nav_links)

    latest = greetings[-1]
    return render_template_string(f"""
        <h2>✅ Greeting Result</h2>
        <p>Good {latest['time']}, {latest['name']}!</p>
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
