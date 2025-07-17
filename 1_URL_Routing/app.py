from flask import Flask
from markupsafe import escape


app = Flask(__name__)

# 1. /hello/<name>
@app.route("/hello/<name>")
def hello(name):
    return f"Hello, {escape(name)}!"

# 2. /square/<int:number>
@app.route("/square/<int:number>")
def square(number):
    return f"The square of {number} is {number ** 2}"

# 3. /greet/<name>/<int:age>
@app.route("/greet/<name>/<int:age>")
def greet(name, age):
    return f"Hello {escape(name)}, you are {age} years old."

# 4. /status/<username>/<status>
@app.route("/status/<username>/<status>")
def user_status(username, status):
    return f"{escape(username)} has set their status to '{escape(status)}'."

# 5. /price/<float:amount>
@app.route("/price/<float:amount>")
def price(amount):
    return f"The price is ${amount:.2f}"

# 6. /profile/<username>
@app.route("/profile/<username>")
def profile(username):
    return f"""
    <h2>User Profile</h2>
    <p>Username: {escape(username)}</p>
    <p>Status: Active</p>
    """

# 7. /math/<int:x>/<int:y>
@app.route("/math/<int:x>/<int:y>")
def math_ops(x, y):
    return f"""
    Sum: {x + y} <br>
    Difference: {x - y} <br>
    Product: {x * y}
    """

# 8. /file/<path:filename>
@app.route("/file/<path:filename>")
def file_path(filename):
    return f"The full file path is: {escape(filename)}"

# 9. /color/<color>
@app.route("/color/<string:color>")
def show_color(color):
    return f'<h2 style="color:{escape(color)};">This is {color} text!</h2>'

# 10. /language/<lang>
@app.route("/language/<lang>")
def language_check(lang):
    supported = ["python", "java", "c++"]
    if lang.lower() in supported:
        return f"{escape(lang)} is supported."
    return f"{escape(lang)} is not supported."

# 11. /user/<username> check if in list
@app.route("/user/<username>")
def check_user(username):
    valid_users = ["alice", "bob", "charlie"]
    if username.lower() in valid_users:
        return f"Welcome back, {escape(username)}!"
    return "User not found."

# 12. /country/<code>
@app.route("/country/<code>")
def country_name(code):
    countries = {
        "us": "United States",
        "in": "India",
        "uk": "United Kingdom"
    }
    full_name = countries.get(code.lower(), "Unknown Country Code")
    return f"The country for code '{code.upper()}' is {full_name}"

# 13. Debug print inside function
@app.route("/debug/<info>")
def debug_print(info):
    print(f"Debug: Received -> {info}")
    return f"Check your terminal for debug info."

# 14. Triple-quoted formatted HTML
@app.route("/html/<title>/<message>")
def formatted_html(title, message):
    return f"""
    <html>
        <head><title>{escape(title)}</title></head>
        <body>
            <h1>{escape(title)}</h1>
            <p>{escape(message)}</p>
        </body>
    </html>
    """

# 15. /error/<code>
@app.route("/error/<int:code>")
def error_page(code):
    error_messages = {
        404: "Page not found.",
        500: "Server error.",
        403: "Forbidden access."
    }
    return error_messages.get(code, "Unknown error code.")

if __name__ == "__main__":
    app.run(debug=True)
