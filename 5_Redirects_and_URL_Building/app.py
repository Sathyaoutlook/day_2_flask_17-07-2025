from flask import Flask, redirect, url_for, request

app = Flask(__name__)

# 1. /start redirects to /home
@app.route('/start')
def start():
    return redirect(url_for('home'))

@app.route('/home')
def home():
    return "<h1>Welcome to Home Page!</h1>"

# 2. /dashboard redirects to /login (simulate user not logged in)
@app.route('/dashboard')
def dashboard():
    # Simulate condition: not logged in
    logged_in = False
    if not logged_in:
        return redirect(url_for('login'))
    return "<h1>Welcome to your Dashboard!</h1>"

@app.route('/login')
def login():
    return "<h1>Please log in to continue.</h1>"

# 3. Dynamically build link with url_for for /profile
@app.route('/make-link')
def make_link():
    return f'''
        <h2>Generated link:</h2>
        <a href="{url_for('profile', username='mahesh')}">Go to Mahesh's Profile</a>
    '''

# 4. Page with multiple HTML links built using url_for()
@app.route('/links')
def links():
    return f'''
        <h3>Navigation:</h3>
        <ul>
            <li><a href="{url_for('home')}">Home</a></li>
            <li><a href="{url_for('dashboard')}">Dashboard</a></li>
            <li><a href="{url_for('make_link')}">Make Link</a></li>
            <li><a href="{url_for('profile', username='guest')}">Guest Profile</a></li>
        </ul>
    '''

@app.route('/profile/<username>')
def profile(username):
    return f"<h2>Welcome, {username}!</h2>"

# 5. Redirect after form submission to /thankyou
@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        return redirect(url_for('thankyou'))
    return '''
        <form method="POST">
            <input name="name" placeholder="Enter name">
            <input type="submit" value="Submit">
        </form>
    '''

@app.route('/thankyou')
def thankyou():
    return "<h2>Thank you for submitting the form!</h2>"

if __name__ == '__main__':
    app.run(debug=True)

'''
Try These:
Visit /start → redirects to /home

Visit /dashboard → redirects to /login

Visit /make-link → shows clickable dynamic profile link

Visit /links → shows navigation built using url_for()

Submit form at /form → redirects to /thankyou
'''