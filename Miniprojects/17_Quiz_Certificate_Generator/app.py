from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

certificates = []


nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/quiz-form">📝 Fill Quiz Form</a></li>
        <li><a href="/certificate/John/9">📄 View Sample Certificate</a></li>
        <li><a href="/certificates?score=10">🏆 Top Scorers (Score = 10)</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('quiz_form'))

@app.route('/quiz-form', methods=['GET'])
def quiz_form():
    return render_template_string(f"""
        <h2>🎓 Quiz Certificate Generator</h2>
        <form method="POST" action="/submit-quiz">
            Name: <input type="text" name="name" required><br><br>
            Score (0–10): <input type="number" name="score" min="0" max="10" required><br><br>
            <button type="submit">Generate Certificate</button>
        </form>
        {nav_links}
    """)

@app.route('/submit-quiz', methods=['POST'])
def submit_quiz():
    name = request.form.get('name')
    score = request.form.get('score')
    certificates.append({'name': name, 'score': int(score)})
    return redirect(url_for('certificate', name=name, score=score))

@app.route('/certificate/<name>/<score>')
def certificate(name, score):
    return render_template_string(f"""
        <h2>🏅 Certificate of Achievement</h2>
        <p>Congratulations <strong>{name}</strong>!</p>
        <p>You scored <strong>{score}</strong> in the quiz.</p>
        {nav_links}
    """)

@app.route('/certificates')
def certificate_filter():
    score_filter = request.args.get('score')
    if score_filter:
        filtered = [c for c in certificates if str(c['score']) == score_filter]
        items = "<ul>" + "".join([f"<li>{c['name']} - {c['score']}</li>" for c in filtered]) + "</ul>" if filtered else "<p>No matches found.</p>"
    else:
        items = "<p>No score specified.</p>"

    return render_template_string(f"""
        <h2>🏆 Filtered Certificates (Score: {score_filter})</h2>
        {items}
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
