from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "GPS Microservice Running"

@app.route("/location")
def location():
    data = {
        "place": "Classroom",
        "latitude": 12.9716,
        "longitude": 77.5946
    }
    return jsonify(data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
