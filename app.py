
from flask import Flask

app = Flask(__name__)

# Sample car inventory
cars = [
    {"name": "Toyota Camry 2022", "price": "₦35,000,000"},
    {"name": "Mercedes-Benz GLE 2021", "price": "₦65,000,000"},
    {"name": "Lexus RX 350 2020", "price": "₦48,000,000"},
    {"name": "Honda Accord 2022", "price": "₦38,000,000"}
]

@app.route("/")
def home():
    return """
    <h1>Welcome to Azure Car Marketplace</h1>
    <p>Find your next dream car with us.</p>
    <a href="/cars">View Available Cars</a>
    """

@app.route("/cars")
def show_cars():
    html = "<h1>Available Cars</h1>"

    for car in cars:
        html += f"""
        <div>
            <h2>{car['name']}</h2>
            <p>Price: {car['price']}</p>
            <hr>
        </div>
        """

    html += '<a href="/">Back to Home</a>'
    return html

if __name__ == "__main__":
    app.run(debug=True)
