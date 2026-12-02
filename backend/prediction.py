
# this file will use the trained rainfall model to predict rainfall for the next 7 days

import joblib
import pandas as pd
from pathlib import Path

from backend.weather_api import get_coordinates, get_weather_data


# loading the saved model

model_path = Path(__file__).resolve().parent.parent / "rainfall_model.pkl"
model = joblib.load(model_path)


# features must be in the same order used during model training

features = [
    'day',
    'pressure',
    'dewpoint',
    'humidity',
    'cloud',
    'sunshine',
    'winddirection',
    'windspeed'
]


def predict_rainfall(forecast):

    predictions = []

    for day_data in forecast:

        # extracting model input features

        input_data = {
            feature: day_data[feature]
            for feature in features
        }

        # converting input data into a DataFrame

        input_df = pd.DataFrame([input_data], columns=features)

        # making prediction

        prediction = int(model.predict(input_df)[0])

        # getting prediction probabilities

        probabilities = model.predict_proba(input_df)[0]

        classes = list(model.classes_)

        rain_probability = probabilities[classes.index(1)] * 100
        no_rain_probability = probabilities[classes.index(0)] * 100

        predictions.append({
            "date": day_data["date"],
            "prediction": "Rain" if prediction == 1 else "No Rain",
            "rain_probability": round(rain_probability, 2),
            "no_rain_probability": round(no_rain_probability, 2)
        })

    return predictions


if __name__ == "__main__":

    city = "Jaipur"

    location = get_coordinates(city)

    if location:

        print("Location:", location["city"], location["country"])

        weather = get_weather_data(
            location["latitude"],
            location["longitude"]
        )

        forecast = weather["daily_forecast"]

        results = predict_rainfall(forecast)

        print("\n7-Day Rainfall Prediction:")

        for result in results:

            print("\nDate:", result["date"])
            print("Prediction:", result["prediction"])
            print("Rain Probability:", result["rain_probability"], "%")
            print("No Rain Probability:", result["no_rain_probability"], "%")

    else:
        print("Location not found.")
