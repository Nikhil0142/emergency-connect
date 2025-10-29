from flask import Flask, render_template, request
import geocoder

app = Flask(__name__)

# Fake user data
user_data = {
    "name": "User",
    "address": "Nashik, Maharashtra, India"
}

# Emergency numbers
emergency_numbers = {
    "police": "100",
    "medical": "108",
    "fire": "101"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/alert", methods=["POST"])
def alert():
    service = request.form.get("service").lower()  # <-- convert to lowercase

    # Get location
    g = geocoder.ip('me')
    location = g.latlng if g.ok else ["Unknown", "Unknown"]

    # Fetch emergency number
    number = emergency_numbers.get(service, "Not Available")

    return render_template(
        "success.html",
        service=service.capitalize(),
        user=user_data,
        number=number,
        location=location
    )

if __name__ == "__main__":
    app.run(debug=True)
