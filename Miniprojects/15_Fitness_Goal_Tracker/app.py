from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

goals = []

# Navigation Links
nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/goal">🏋️ Submit Fitness Goal</a></li>
        <li><a href="/goal-status/John">📋 View Sample Goal Status</a></li>
        <li><a href="/goals?type=weight">⚖️ View Goals by Type: Weight</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('goal_form'))

@app.route('/goal', methods=['GET'])
def goal_form():
    return render_template_string(f"""
        <h2>💪 Fitness Goal Tracker</h2>
        <form method="POST" action="/goal-submit">
            Name: <input type="text" name="name" required><br><br>
            Goal Type:
            <select name="type" required>
                <option value="weight">Weight Loss</option>
                <option value="muscle">Muscle Gain</option>
                <option value="cardio">Cardio Fitness</option>
            </select><br><br>
            <button type="submit">Submit Goal</button>
        </form>
        {nav_links}
    """)

@app.route('/goal-submit', methods=['POST'])
def submit_goal():
    name = request.form.get('name')
    goal_type = request.form.get('type')
    goals.append({'name': name, 'type': goal_type})
    return redirect(url_for('goal_status', name=name))

@app.route('/goal-status/<name>')
def goal_status(name):
    goal = next((g for g in goals if g['name'].lower() == name.lower()), None)
    if goal:
        message = f"{goal['name']} is working on: {goal['type'].title()}!"
    else:
        message = "Goal not found."
    return render_template_string(f"""
        <h2>📋 Goal Status</h2>
        <p>{message}</p>
        {nav_links}
    """)

@app.route('/goals')
def view_goals():
    goal_type = request.args.get('type')
    filtered = [g for g in goals if g['type'] == goal_type] if goal_type else goals
    if filtered:
        items = "<ul>" + "".join([f"<li>{g['name']} → {g['type'].title()}</li>" for g in filtered]) + "</ul>"
    else:
        items = "<p>No goals found for this type.</p>"

    return render_template_string(f"""
        <h2>🏃 Goals by Type: {goal_type.title() if goal_type else 'All'}</h2>
        {items}
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
