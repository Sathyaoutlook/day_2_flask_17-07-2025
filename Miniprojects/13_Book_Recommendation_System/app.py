from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

recommendations = []

sample_books = {
    "sci-fi": ["Dune", "Ender's Game", "The Martian"],
    "romance": ["Pride and Prejudice", "The Notebook", "Me Before You"],
    "mystery": ["Gone Girl", "Sherlock Holmes", "The Girl with the Dragon Tattoo"]
}

nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/recommend">📚 Recommend a Book</a></li>
        <li><a href="/books?genre=sci-fi">🧪 Sci-Fi Books</a></li>
        <li><a href="/book/Dune">🔍 View Book: Dune</a></li>
        <li><a href="/thanks/Arivu">🙏 Sample Thank You</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('recommend'))

@app.route('/recommend', methods=['GET'])
def recommend():
    return render_template_string(f"""
        <h2>📚 Book Recommendation Form</h2>
        <form action="/show-recommendation" method="POST">
            Name: <input type="text" name="name" required><br><br>
            Select Genre:
            <select name="genre" required>
                <option value="sci-fi">Sci-Fi</option>
                <option value="romance">Romance</option>
                <option value="mystery">Mystery</option>
            </select><br><br>
            <button type="submit">Get Recommendation</button>
        </form>
        {nav_links}
    """)

@app.route('/show-recommendation', methods=['POST'])
def show_recommendation():
    name = request.form.get('name')
    genre = request.form.get('genre')
    recommendations.append({'name': name, 'genre': genre})
    return redirect(url_for('thanks', user=name))

@app.route('/thanks/<user>')
def thanks(user):
    return render_template_string(f"""
        <h2>🙏 Thanks, {user}!</h2>
        <p>Your book recommendation is on the way!</p>
        {nav_links}
    """)

@app.route('/books')
def books():
    genre = request.args.get('genre')
    book_list = sample_books.get(genre, [])
    if book_list:
        items = "<ul>" + "".join([f"<li>{book}</li>" for book in book_list]) + "</ul>"
    else:
        items = "<p>No books found for this genre.</p>"

    return render_template_string(f"""
        <h2>📖 Books in Genre: {genre}</h2>
        {items}
        {nav_links}
    """)

@app.route('/book/<title>')
def book_detail(title):
    return render_template_string(f"""
        <h2>📘 Book Detail</h2>
        <p>You selected: <strong>{title}</strong></p>
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
