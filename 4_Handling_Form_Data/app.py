from flask import Flask, request, render_template_string

app = Flask(__name__)

# 1. /contact form to accept name and message
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        message = request.form.get('message')
        # 4. Basic validation
        if not name or not message:
            return "Both fields are required!"
        # 5. Styled HTML response
        return f"<h3>Thank you, {name}!</h3><p>Your message: {message}</p>"
    return '''
        <form method="POST">
            Name: <input name="name"><br>
            Message: <textarea name="message"></textarea><br>
            <input type="submit" value="Send">
        </form>
    '''

# 2 & 6. Safely using form.get to avoid KeyError
@app.route('/safe-form', methods=['POST'])
def safe_form():
    field = request.form.get('field', 'Default Value')
    return f"Received: {field}"

# 3. Show thank you page after contact form
@app.route('/thankyou')
def thankyou():
    return "Thanks for contacting us!"

# 7. Feedback form with rating
@app.route('/rate', methods=['GET', 'POST'])
def rate():
    if request.method == 'POST':
        rating = request.form.get('rating')
        return f"Thanks for rating us: {rating}/5"
    return '''
        <form method="POST">
            Rate us (1-5): <input type="number" name="rating" min="1" max="5"><br>
            <input type="submit" value="Submit">
        </form>
    '''

# 8. Print form data to terminal
@app.route('/log-data', methods=['POST'])
def log_data():
    data = request.form.to_dict()
    print("Form Data Submitted:", data)
    return "Data logged on server"

# 9 & 10. /register form and show as JSON-like dictionary
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        user_data = {
            "name": request.form.get('name'),
            "email": request.form.get('email'),
            "password": request.form.get('password')
        }
        return f"<pre>{user_data}</pre>"
    return '''
        <form method="POST">
            Name: <input name="name"><br>
            Email: <input name="email"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Register">
        </form>
    '''

if __name__ == '__main__':
    app.run(debug=True)

'''
Try These Pages:
/contact — name and message form

/safe-form — send POST with a field

/thankyou — static thank-you page

/rate — rate between 1-5

/log-data — use curl or POST from browser to log data

/register — full form and show result like JSON
'''