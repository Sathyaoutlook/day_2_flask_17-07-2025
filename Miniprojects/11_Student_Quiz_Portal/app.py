from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

quiz_submissions = []

nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/quiz">📝 Take the Quiz</a></li>
        <li><a href="/quiz-summary/John">📄 View Sample Summary</a></li>
        <li><a href="/leaderboard?score=10">🏆 Filter Leaderboard (Score 10)</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('quiz'))

@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    if request.method == 'POST':
        name = request.form.get('name')
        q1 = request.form.get('q1')
        q2 = request.form.get('q2')
        q3 = request.form.get('q3')

        score = 0
        score += 1 if q1 == 'a' else 0
        score += 1 if q2 == 'b' else 0
        score += 1 if q3 == 'c' else 0

        quiz_submissions.append({'name': name, 'score': score, 'answers': [q1, q2, q3]})

        return redirect(url_for('quiz_summary', name=name))
    return render_template_string(f"""
        <h2>📝 Student Quiz</h2>
        <form method="POST">
            Name: <input type="text" name="name" required><br><br>
            1. Capital of France?<br>
            <input type="radio" name="q1" value="a"> Paris<br>
            <input type="radio" name="q1" value="b"> Berlin<br>
            <input type="radio" name="q1" value="c"> Rome<br><br>

            2. Python is a:<br>
            <input type="radio" name="q2" value="a"> Snake<br>
            <input type="radio" name="q2" value="b"> Programming Language<br>
            <input type="radio" name="q2" value="c"> Car<br><br>

            3. HTML stands for:<br>
            <input type="radio" name="q3" value="a"> How To Make Lasagna<br>
            <input type="radio" name="q3" value="b"> HighText Machine Language<br>
            <input type="radio" name="q3" value="c"> HyperText Markup Language<br><br>

            <button type="submit">Submit Quiz</button>
        </form>
        {nav_links}
    """)

@app.route('/quiz-summary/<name>')
def quiz_summary(name):
    result = next((sub for sub in quiz_submissions if sub['name'] == name), None)
    if not result:
        return render_template_string("<p>No quiz data found.</p>" + nav_links)

    answers = ''.join(f"<li>Q{i+1}: {ans.upper()}</li>" for i, ans in enumerate(result['answers']))
    return render_template_string(f"""
        <h2>📄 Quiz Summary for {name}</h2>
        <p>Score: {result['score']}/3</p>
        <ul>{answers}</ul>
        {nav_links}
    """)

@app.route('/leaderboard')
def leaderboard():
    score_filter = request.args.get('score')
    if score_filter:
        filtered = [q for q in quiz_submissions if str(q['score']) == score_filter]
    else:
        filtered = quiz_submissions

    entries = ''.join(f"<li>{q['name']} - {q['score']}/3</li>" for q in filtered) or "<li>No matching entries.</li>"
    return render_template_string(f"""
        <h2>🏆 Leaderboard</h2>
        <ul>{entries}</ul>
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
