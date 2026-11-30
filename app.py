from flask import Flask, request, render_template
import numpy as np
import pickle

# Load model and scalers
model = pickle.load(open("model.pkl", "rb"))
sc = pickle.load(open("standscaler.pkl", "rb"))
mx = pickle.load(open("minmaxscaler.pkl", "rb"))

app = Flask(__name__)

# Crop dictionary
crop_dict = {
    1: "Rice",
    2: "Maize",
    3: "Jute",
    4: "Cotton",
    5: "Coconut",
    6: "Papaya",
    7: "Orange",
    8: "Apple",
    9: "Muskmelon",
    10: "Watermelon",
    11: "Grapes",
    12: "Mango",
    13: "Banana",
    14: "Pomegranate",
    15: "Lentil",
    16: "Blackgram",
    17: "Mungbean",
    18: "Mothbeans",
    19: "Pigeonpeas",
    20: "Kidneybeans",
    21: "Chickpea",
    22: "Coffee"
}

# Crop images
crop_image_dict = {
    "Rice": "rice.png",
    "Maize": "maize.png",
    "Jute": "jute.png",
    "Cotton": "cotton.png",
    "Coconut": "coconut.png",
    "Papaya": "papaya.png",
    "Orange": "orange.png",
    "Apple": "apple.png",
    "Muskmelon": "muskmelon.png",
    "Watermelon": "watermelon.png",
    "Grapes": "grapes.png",
    "Mango": "mango.png",
    "Banana": "banana.png",
    "Pomegranate": "pomegranate.png",
    "Lentil": "lentil.png",
    "Blackgram": "blackgram.png",
    "Mungbean": "mungbean.png",
    "Mothbeans": "mothbeans.png",
    "Pigeonpeas": "pigeonpeas.png",
    "Kidneybeans": "kidneybeans.png",
    "Chickpea": "chickpea.png",
    "Coffee": "coffee.png"
}


def validate_inputs(n, p, k, temp, humidity, ph, rainfall):
    """Validate all input values."""

    if not (0 <= n <= 140):
        return "Nitrogen must be between 0 and 140 mg/kg."

    if not (5 <= p <= 145):
        return "Phosphorus must be between 5 and 145 mg/kg."

    if not (5 <= k <= 300):
        return "Potassium must be between 5 and 300 mg/kg."

    if not (10 <= temp <= 40):
        return "Temperature must be between 10°C and 40°C."

    if not (20 <= humidity <= 95):
        return "Humidity must be between 20% and 95%."

    if not (4.5 <= ph <= 9.0):
        return "Soil pH must be between 4.5 and 9.0."

    if not (20 <= rainfall <= 300):
        return "Rainfall must be between 20 mm and 300 mm."

    return None


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/crops")
def crops():
    return render_template("crops.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:

        print(request.form)  # Debug: Print the form data to check what is being received

        # Read input values
        N = request.form.get("Nitrogen")
        P = request.form.get("Phosphorus")
        K = request.form.get("Potassium")
        temp = request.form.get("Temperature")
        humidity = request.form.get("Humidity")
        ph = request.form.get("pH")
        rainfall = request.form.get("Rainfall")

        # Check for empty fields
        if not all([N, P, K, temp, humidity, ph, rainfall]):
            raise ValueError("Please fill in all input fields.")

        # Convert to float
        N = float(N)
        P = float(P)
        K = float(K)
        temp = float(temp)
        humidity = float(humidity)
        ph = float(ph)
        rainfall = float(rainfall)

        # Validate ranges
        validation_error = validate_inputs(
            N, P, K, temp, humidity, ph, rainfall
        )

        if validation_error:
            return render_template(
                "index.html",
                result="Input error: " + validation_error,
                crop_image="crop.png"
            )

        # Prepare features
        feature_list = [N, P, K, temp, humidity, ph, rainfall]
        features = np.array(feature_list).reshape(1, -1)

        # Scale features
        features = mx.transform(features)
        features = sc.transform(features)

        # Predict crop
        prediction = model.predict(features)[0]
        # Printing the prediction for debugging purposes
        print("Prediction:", prediction)

        # Get crop name
        crop = crop_dict.get(prediction)

        if crop:
            result = f"🌱 {crop} is the best crop to cultivate under these conditions."
            crop_image = crop_image_dict.get(crop, "default.png")
        else:
            result = "Sorry! Unable to recommend a suitable crop."
            crop_image = "crop.png"

        return render_template(
            "index.html",
            result=result,
            crop_image=crop_image
        )

    except ValueError as e:
        return render_template(
            "index.html",
            result=f"Input error: {e}",
            crop_image="crop.png"
        )

    except Exception as e:
        print(e)
        return render_template(
            "index.html",
            result=f"Error: {e}",
            crop_image="crop.png"
        )

if __name__ == "__main__":
    app.run(debug=True)
