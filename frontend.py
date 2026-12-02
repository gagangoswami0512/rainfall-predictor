
import streamlit as st
import pandas as pd

from backend.weather_api import get_coordinates, get_weather_data
from backend.prediction import predict_rainfall


# Page configuration

st.set_page_config(
    page_title="Rainfall Prediction",
    page_icon="🌧️",
    layout="wide"
)


# Custom styling

st.markdown("""
<style>
    .main {
        background-color: #f8fafc;
    }

    h1 {
        color: #163a5f;
        font-weight: 700;
    }

    h2, h3 {
        color: #234e70;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 16px;
        border-radius: 10px;
        border: 1px solid #e2e8f0;
    }

    div.stButton > button {
        border-radius: 8px;
        font-weight: 600;
    }

    .subtitle {
        color: #64748b;
        font-size: 16px;
    }
</style>
""", unsafe_allow_html=True)


# Application title

st.title("🌧️ Rainfall Prediction Dashboard")

st.markdown(
    '<p class="subtitle">Weather monitoring and machine learning based rainfall prediction</p>',
    unsafe_allow_html=True
)

st.divider()


# Location search

st.subheader("📍 Search Location")

col1, col2 = st.columns([4, 1])

with col1:
    city = st.text_input(
        "City Name",
        placeholder="Enter a city name (e.g. Jaipur, Delhi, Mumbai)"
    )

with col2:
    st.write("")
    st.write("")
    search = st.button(
        "Get Weather",
        type="primary",
        use_container_width=True
    )


# Fetching weather data

if search:

    if not city.strip():
        st.warning("Please enter a city name.")

    else:

        try:

            with st.spinner("Fetching weather information..."):

                location = get_coordinates(city.strip())

                if location is None:
                    st.error("Location not found. Please try another city.")

                else:

                    weather = get_weather_data(
                        location["latitude"],
                        location["longitude"]
                    )

                    current = weather["current_weather"]
                    forecast = weather["daily_forecast"]

                    # Predicting rainfall

                    predictions = predict_rainfall(forecast)

                    # Storing results

                    st.session_state["location"] = location
                    st.session_state["current"] = current
                    st.session_state["forecast"] = forecast
                    st.session_state["predictions"] = predictions

        except Exception as e:
            st.error(f"Unable to fetch weather data: {e}")


# Displaying results

if "predictions" in st.session_state:

    location = st.session_state["location"]
    current = st.session_state["current"]
    forecast = st.session_state["forecast"]
    predictions = st.session_state["predictions"]


    # Location information

    st.divider()

    st.header(
        f"Weather Overview - {location['city']}, {location['country']}"
    )

    st.caption(
        f"Latitude: {location['latitude']} | "
        f"Longitude: {location['longitude']}"
    )


    # Current weather

    st.subheader("Current Weather Conditions")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Temperature",
        f"{current['temperature']} °C"
    )

    col2.metric(
        "Feels Like",
        f"{current['apparent_temperature']} °C"
    )

    col3.metric(
        "Humidity",
        f"{current['humidity']}%"
    )

    col4.metric(
        "Cloud Cover",
        f"{current['cloud']}%"
    )


    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Pressure",
        f"{current['pressure']} hPa"
    )

    col2.metric(
        "Wind Speed",
        f"{current['wind_speed']} km/h"
    )

    col3.metric(
        "Wind Direction",
        f"{current['wind_direction']}°"
    )

    col4.metric(
        "Rainfall",
        f"{current['rain']} mm"
    )


    # Weather forecast

    st.divider()

    st.subheader("7-Day Weather Forecast")

    forecast_df = pd.DataFrame(forecast)

    forecast_display = forecast_df[
        [
            "date",
            "pressure",
            "dewpoint",
            "humidity",
            "cloud",
            "sunshine",
            "winddirection",
            "windspeed"
        ]
    ].copy()

    forecast_display.columns = [
        "Date",
        "Pressure (hPa)",
        "Dewpoint (°C)",
        "Humidity (%)",
        "Cloud Cover (%)",
        "Sunshine (hrs)",
        "Wind Direction (°)",
        "Wind Speed (km/h)"
    ]

    st.dataframe(
        forecast_display,
        use_container_width=True,
        hide_index=True
    )


    # Rainfall predictions

    st.divider()

    st.subheader("Machine Learning - Rainfall Prediction")

    rain_days = sum(
        1 for result in predictions
        if result["prediction"] == "Rain"
    )

    no_rain_days = len(predictions) - rain_days

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Forecast Days",
        len(predictions)
    )

    col2.metric(
        "Rain Predicted",
        rain_days
    )

    col3.metric(
        "No Rain Predicted",
        no_rain_days
    )


    # Prediction table

    st.write("Daily Prediction Results")

    prediction_df = pd.DataFrame(predictions)

    prediction_display = prediction_df[
        [
            "date",
            "prediction",
            "rain_probability",
            "no_rain_probability"
        ]
    ].copy()

    prediction_display.columns = [
        "Date",
        "Prediction",
        "Rain Probability (%)",
        "No Rain Probability (%)"
    ]

    st.dataframe(
        prediction_display,
        use_container_width=True,
        hide_index=True
    )


    # Detailed daily predictions

    st.subheader("Daily Prediction Details")

    for result in predictions:

        with st.expander(
            f"{result['date']} - {result['prediction']}"
        ):

            if result["prediction"] == "Rain":
                st.warning("Rain is predicted for this day.")

            else:
                st.success("No Rain is predicted for this day.")

            col1, col2 = st.columns(2)

            col1.metric(
                "Rain Probability",
                f"{result['rain_probability']}%"
            )

            col2.metric(
                "No Rain Probability",
                f"{result['no_rain_probability']}%"
            )

            st.progress(
                int(result["rain_probability"])
            )


    # Rainfall probability chart

    st.divider()

    st.subheader("Rainfall Probability Analysis")

    chart_df = prediction_df[
        ["date", "rain_probability"]
    ].copy()

    chart_df = chart_df.set_index("date")

    st.bar_chart(
        chart_df,
        y_label="Rain Probability (%)"
    )


    # Disclaimer

    st.info(
        "Note: Rainfall predictions are generated using a trained "
        "Random Forest model. Prediction probabilities are model "
        "estimates and should not be treated as guaranteed weather forecasts."
    )


# Footer

st.divider()

st.caption(
    "Rainfall Prediction Application Usage | "
    "Python • Streamlit • Scikit-learn • Open-Meteo API"
)
