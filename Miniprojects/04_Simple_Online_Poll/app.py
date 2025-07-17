from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)
votes = []


nav_links = """
    <hr>
    <h3>🔗 Poll Navigation</h3>
    <ul>
        <li><a href="/poll">🗳️ Vote in Poll</a></li>
        <li><a href="/result?option=A">📊 View Results for Option A</a></li>
        <li><a href="/voter/John">🙋‍♂️ See What John Voted</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('poll_form'))

@app.route('/poll')
def poll_form():
    return render_template_string(f"""
        <h2>🗳️ Vote in Our Poll</h2>
        <form method="POST" action="/vote">
            Name: <input type="text" name="name" required><br>
            Vote:
            <select name="option">
                <option value="A">Option A</option>
                <option value="B">Option B</option>
                <option value="C">Option C</option>
            </select><br>
            <button type="submit">Submit Vote</button>
        </form>
        {nav_links}
    """)

@app.route('/vote', methods=['POST'])
def vote():
    name = request.form.get('name')
    option = request.form.get('option')
    votes.append({'name': name, 'option': option})
    return redirect(url_for('show_result', option=option))

@app.route('/result')
def show_result():
    option = request.args.get('option')
    if option:
        count = sum(1 for v in votes if v['option'] == option)
        return render_template_string(f"""
            <h2>📊 Results for Option {option}</h2>
            <p>Total Votes: {count}</p>
            {nav_links}
        """)
    else:
        return render_template_string(f"""
            <h2>📊 All Poll Results</h2>
            <p>Use /result?option=A to filter votes by option.</p>
            {nav_links}
        """)

@app.route('/voter/<name>')
def voter_choice(name):
    found = next((v for v in votes if v['name'].lower() == name.lower()), None)
    if found:
        return render_template_string(f"""
            <h2>🙋 {name}'s Vote</h2>
            <p>Voted for: {found['option']}</p>
            {nav_links}
        """)
    else:
        return render_template_string(f"""
            <h2>❌ No Vote Found for {name}</h2>
            {nav_links}
        """)

if __name__ == '__main__':
    app.run(debug=True)
