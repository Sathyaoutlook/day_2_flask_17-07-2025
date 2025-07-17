from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

bug_reports = []

nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/report">🐞 Report a Bug</a></li>
        <li><a href="/report-confirm">✅ Report Confirmation</a></li>
        <li><a href="/bugs?priority=high">📋 High Priority Bugs</a></li>
        <li><a href="/bug/0">🔍 View First Bug (if exists)</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('report_bug'))

@app.route('/report', methods=['GET', 'POST'])
def report_bug():
    if request.method == 'POST':
        title = request.form.get("title")
        description = request.form.get("description")
        priority = request.form.get("priority")
        bug_reports.append({"title": title, "description": description, "priority": priority})
        return redirect(url_for("report_confirm"))
    return render_template_string(f"""
        <h2>🐛 Bug Reporting Form</h2>
        <form method="POST">
            Title: <input type="text" name="title"><br>
            Description: <textarea name="description"></textarea><br>
            Priority:
            <select name="priority">
                <option>low</option>
                <option>medium</option>
                <option>high</option>
            </select><br>
            <button type="submit">Submit Bug</button>
        </form>
        {nav_links}
    """)

@app.route('/submit-report', methods=['POST'])
def submit_report():
    
    return redirect(url_for('report_confirm'))

@app.route('/report-confirm')
def report_confirm():
    return render_template_string(f"""
        <h2>✅ Bug Report Submitted</h2>
        <p>Your report has been recorded. Thank you!</p>
        {nav_links}
    """)

@app.route('/bugs')
def view_bugs():
    priority = request.args.get("priority")
    if priority:
        filtered = [b for b in bug_reports if b["priority"].lower() == priority.lower()]
    else:
        filtered = bug_reports
    bugs_html = "".join([
        f"<li><strong>{i}. {b['title']}</strong> - {b['priority'].title()} Priority</li>"
        for i, b in enumerate(filtered)
    ])
    return render_template_string(f"""
        <h2>📝 Bug List</h2>
        <ul>{bugs_html if bugs_html else "<li>No bugs reported.</li>"}</ul>
        {nav_links}
    """)

@app.route('/bug/<int:id>')
def bug_detail(id):
    if 0 <= id < len(bug_reports):
        b = bug_reports[id]
        return render_template_string(f"""
            <h2>🐞 Bug #{id}</h2>
            <p><strong>Title:</strong> {b['title']}</p>
            <p><strong>Description:</strong> {b['description']}</p>
            <p><strong>Priority:</strong> {b['priority']}</p>
            {nav_links}
        """)
    else:
        return render_template_string(f"""
            <h2>❌ Bug Not Found</h2>
            <p>No bug with ID {id}.</p>
            {nav_links}
        """)

if __name__ == '__main__':
    app.run(debug=True)
