from flask import Flask, request, render_template_string

app = Flask(__name__)

# 1. /search?keyword=flask
@app.route('/search')
def search():
    keyword = request.args.get('keyword')
    if keyword:
        return f"Search keyword: {keyword}"
    return "No keyword provided"

# 2. /filter?type=shirt&color=blue&size=M
@app.route('/filter')
def filter_items():
    item_type = request.args.get('type')
    color = request.args.get('color')
    size = request.args.get('size')
    return f"Type: {item_type}, Color: {color}, Size: {size}"

# 3. /search (reused): return 'No keyword found' if missing
# Already handled in route #1

# 4. Loop through all query parameters
@app.route('/all-params')
def all_params():
    if not request.args:
        return "No query parameters provided"
    html = "<ul>"
    for key, value in request.args.items():
        html += f"<li>{key}: {value}</li>"
    html += "</ul>"
    return html

# 5. /greet?name=John
@app.route('/greet')
def greet_query():
    name = request.args.get('name', 'Guest')
    return f"Hello, {name}!"

# 6. Optional /profile?mode=admin
@app.route('/profile')
def profile():
    mode = request.args.get('mode', 'user')
    return f"Profile loaded in {mode} mode."

# 7. Show number of query params
@app.route('/count-params')
def count_params():
    return f"Total query parameters: {len(request.args)}"

# 8. Format query params in HTML table
@app.route('/params-table')
def params_table():
    if not request.args:
        return "No query parameters"
    rows = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in request.args.items())
    return f"<table border='1'><tr><th>Key</th><th>Value</th></tr>{rows}</table>"

# 9. Check for debug=true
@app.route('/check-debug')
def check_debug():
    if request.args.get('debug') == 'true':
        return "Debug mode is ON"
    return "Debug mode is OFF"

# 10. /display/<name>?lang=en
@app.route('/display/<name>')
def display(name):
    lang = request.args.get('lang', 'en')
    return f"Name: {name}, Language: {lang}"

if __name__ == '__main__':
    app.run(debug=True)


'''
/search?keyword=flask

/filter?type=shirt&color=blue&size=M

/all-params?x=1&y=2

/greet?name=Alice

/profile?mode=admin

/count-params?a=1&b=2&c=3

/params-table?name=Sara&age=30

/check-debug?debug=true

/display/John?lang=fr
'''

