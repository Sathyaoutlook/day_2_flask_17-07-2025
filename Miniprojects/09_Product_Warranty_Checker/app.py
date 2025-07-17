from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

warranty_db = {
    "ABC123": {"product": "Laptop", "status": "Valid until Dec 2025"},
    "XYZ789": {"product": "Smartphone", "status": "Expired"},
    "LMN456": {"product": "Tablet", "status": "Valid until June 2026"},
}

nav_links = """
    <hr>
    <h3>🔗 Navigation</h3>
    <ul>
        <li><a href="/check-warranty">🔍 Check Warranty</a></li>
        <li><a href="/result?serial=ABC123">📄 Warranty Result (Example)</a></li>
        <li><a href="/warranty/Laptop">📦 Warranty by Product</a></li>
    </ul>
"""

@app.route('/')
def home():
    return redirect(url_for('check_warranty'))

@app.route('/check-warranty', methods=['GET', 'POST'])
def check_warranty():
    if request.method == 'POST':
        serial = request.form.get("serial")
        return redirect(url_for("warranty_result", serial=serial))
    return render_template_string(f"""
        <h2>🔍 Product Warranty Checker</h2>
        <form method="POST">
            Enter Product Serial Number: <input type="text" name="serial" required><br>
            <button type="submit">Check Warranty</button>
        </form>
        {nav_links}
    """)

@app.route('/result')
def warranty_result():
    serial = request.args.get("serial", "")
    warranty = warranty_db.get(serial.upper())
    if warranty:
        return render_template_string(f"""
            <h2>✅ Warranty Found</h2>
            <p><strong>Product:</strong> {warranty['product']}</p>
            <p><strong>Status:</strong> {warranty['status']}</p>
            {nav_links}
        """)
    else:
        return render_template_string(f"""
            <h2>❌ No Warranty Found</h2>
            <p>No data found for serial number: <strong>{serial}</strong></p>
            {nav_links}
        """)

@app.route('/warranty/<product>')
def warranty_by_product(product):
    matches = [
        (serial, info)
        for serial, info in warranty_db.items()
        if info["product"].lower() == product.lower()
    ]
    if matches:
        rows = "".join([
            f"<li>Serial: {serial} – Status: {info['status']}</li>"
            for serial, info in matches
        ])
    else:
        rows = "<li>No warranties found for that product.</li>"
    return render_template_string(f"""
        <h2>📦 Warranty Info for {product.title()}</h2>
        <ul>{rows}</ul>
        {nav_links}
    """)

if __name__ == '__main__':
    app.run(debug=True)
