from flask import Flask, request, jsonify
from flask_cors import CORS
from weather import get_weather_prediction
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    location = data.get("location")

    if not location:
        return jsonify({"error": "Location is required"}), 400

    try:
        prediction = get_weather_prediction(location)
        return jsonify({"prediction": prediction})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
