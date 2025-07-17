from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

ratings = []


nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/rate">🎬 Rate a Movie</a></li>
        <li><a href="/thank-you/John">🙌 Thank You Page</a></li>
        <li><a href="/ratings?movie=Inception">📊 View Ratings for Inception</a></li>
        <li><a href="/movie/Inception">🎞️ View Movie Info: Inception</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('rate_movie'))

@app.route('/rate', methods=['GET', 'POST'])
def rate_movie():
    if request.method == 'POST':
        name = request.form.get('name')
        movie = request.form.get('movie')
        rating = request.form.get('rating')
        ratings.append({'name': name, 'movie': movie, 'rating': rating})
        return redirect(url_for('thank_you', name=name))
    
    return render_template_string(f"""
        <h2>🎬 Rate a Movie</h2>
        <form method="POST">
            Name: <input type="text" name="name" required><br><br>
            Movie Title: <input type="text" name="movie" required><br><br>
            Rating (1-5): <input type="number" name="rating" min="1" max="5" required><br><br>
            <button type="submit">Submit</button>
        </form>
        {nav_links}
    """)

@app.route('/thank-you/<name>')
def thank_you(name):
    return render_template_string(f"""
        <h2>🙌 Thank You, {name}!</h2>
        <p>Your rating has been submitted.</p>
        {nav_links}
    """)

@app.route('/ratings')
def view_ratings():
    movie = request.args.get('movie')
    if movie:
        filtered = [r for r in ratings if r['movie'].lower() == movie.lower()]
        if filtered:
            result = "<ul>" + "".join([f"<li>{r['name']} rated {r['movie']} {r['rating']}/5</li>" for r in filtered]) + "</ul>"
        else:
            result = "<p>No ratings found for that movie.</p>"
    else:
        result = "<p>Please specify a movie using ?movie=MovieName</p>"
    
    return render_template_string(f"""
        <h2>📊 Movie Ratings for {movie}</h2>
        {result}
        {nav_links}
    """)

@app.route('/movie/<title>')
def movie_info(title):
    filtered = [r for r in ratings if r['movie'].lower() == title.lower()]
    if filtered:
        avg = round(sum(int(r['rating']) for r in filtered) / len(filtered), 2)
        rating_list = "<ul>" + "".join([f"<li>{r['name']}: {r['rating']}/5</li>" for r in filtered]) + "</ul>"
    else:
        avg = "N/A"
        rating_list = "<p>No ratings yet.</p>"

    return render_template_string(f"""
        <h2>🎞️ Movie: {title.title()}</h2>
        <p>Average Rating: {avg}</p>
        <h4>Ratings:</h4>
        {rating_list}
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
