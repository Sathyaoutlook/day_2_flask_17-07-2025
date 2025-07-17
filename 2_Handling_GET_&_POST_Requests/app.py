from flask import Flask, request, render_template_string

app = Flask(__name__)

# 1. Route that returns the current HTTP method
@app.route('/method-check', methods=['GET', 'POST'])
def method_check():
    return f"Current HTTP Method: {request.method}"

# 2. /submit that allows only POST
@app.route('/submit', methods=['POST'])
def submit():
    return "Form submitted successfully using POST!"

# 3. Route that supports both GET and POST
@app.route('/both-methods', methods=['GET', 'POST'])
def both_methods():
    return f"Method used: {request.method}"

# 4 & 5. /login form and show submitted username
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        return f"Welcome, {username}!"
    return '''
        <form method="POST">
            Username: <input name="username">
            <input type="submit" value="Login">
        </form>
    '''

# 6. /admin only allows GET, warns on POST
@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        return "POST not allowed on /admin", 405
    return "Welcome to admin panel!"

# 7. Print method to console on every request
@app.before_request
def log_method():
    print(f"[INFO] Request Method: {request.method}")

# 8. /feedback with textarea (POST)
@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        msg = request.form.get('feedback')
        return f"Thank you for your feedback: {msg}"
    return '''
        <form method="POST">
            Feedback: <textarea name="feedback"></textarea>
            <input type="submit" value="Submit">
        </form>
    '''

# 9. Button that sends POST
@app.route('/post-button', methods=['GET'])
def post_button():
    return '''
        <form action="/submit" method="POST">
            <input type="submit" value="Send POST to /submit">
        </form>
    '''

# 10. Form with both GET and POST methods (for testing behavior)
@app.route('/multi-method', methods=['GET', 'POST'])
def multi_method():
    if request.method == 'POST':
        return "POST received!"
    elif request.method == 'GET':
        return "GET received!"
    return "Unknown method."

if __name__ == '__main__':
    app.run(debug=True)
