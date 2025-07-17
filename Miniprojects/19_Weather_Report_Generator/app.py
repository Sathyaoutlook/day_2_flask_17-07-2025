from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

weather_data = {
    'chennai': {'temp': '32°C', 'condition': 'Sunny'},
    'delhi': {'temp': '38°C', 'condition': 'Hot'},
    'paris': {'temp': '24°C', 'condition': 'Cloudy'},
    'london': {'temp': '20°C', 'condition': 'Rainy'}
}


nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/weather">🌤️ Get Weather Report</a></li>
        <li><a href="/weather-result?city=paris">🔁 Direct Weather Result (Paris)</a></li>
        <li><a href="/weather/paris">📍 View Weather for Paris</a></li>
        <li><a href="/weather?unit=metric">🌡️ Set Unit (Metric)</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('weather_form'))

@app.route('/weather', methods=['GET'])
def weather_form():
    unit = request.args.get('unit', 'celsius')
    return render_template_string(f"""
        <h2>🌤️ Weather Report</h2>
        <form method="POST" action="/weather-result">
            Enter City: <input type="text" name="city" required>
            <button type="submit">Get Weather</button>
        </form>
        <p>Current Unit: {unit}</p>
        {nav_links}
    """)

@app.route('/weather-result', methods=['POST'])
def weather_result():
    city = request.form.get('city', '').lower()
    return redirect(url_for('show_weather', city=city))

@app.route('/weather/<city>')
def show_weather(city):
    city = city.lower()
    data = weather_data.get(city)
    if data:
        return render_template_string(f"""
            <h2>📍 Weather in {city.title()}</h2>
            <p>Temperature: {data['temp']}</p>
            <p>Condition: {data['condition']}</p>
            {nav_links}
        """)
    else:
        return render_template_string(f"""
            <h2>❌ Weather Data Not Found for '{city.title()}'</h2>
            <p>Please try another city.</p>
            {nav_links}
        """)

if __name__ == '__main__':
    app.run(debug=True)
