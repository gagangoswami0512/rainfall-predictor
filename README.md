# Rainfall Prediction

A Machine Learning project that predicts the possibility of rainfall using weather parameters and real-time weather data.

This project uses a trained Random Forest Classifier along with the Open-Meteo API to fetch weather information for a selected city and generate rainfall predictions.

## Features

- Search for weather information by city name
- Fetch current weather data
- Get a 7-day weather forecast
- Predict the possibility of rainfall
- Display rain and no-rain probabilities
- Interactive dashboard built using Streamlit
- Docker support for running the application in a container

## Technologies Used

- **Programming Language:** Python
- **Libraries:** Pandas, NumPy, Scikit-learn, Joblib
- **Machine Learning Algorithm:** Random Forest Classifier
- **Weather API:** Open-Meteo API
- **Frontend:** Streamlit
- **Containerization:** Docker
- **Tools:** VS Code, WSL Ubuntu, Git and GitHub

## Project Structure

```text
rainfall-pred/
│
├── backend/
│   ├── __init__.py
│   ├── weather_api.py
│   └── prediction.py
│
├── data/
│   └── Rainfall.csv
│
├── rainfall_model.pkl
├── frontend.py
├── logic.ipynb
├── requirements.txt
├── requirements-docker.txt
├── Dockerfile
├── .dockerignore
└── .gitignore
```

## Machine Learning Workflow

The following steps were performed to build the prediction model:

1. Loading and exploring the dataset
2. Data cleaning and preprocessing
3. Training a Random Forest Classifier
4. Evaluating model performance
5. Saving the trained model using Joblib
6. Loading the saved model for predictions

### Features Used for Prediction

The model uses the following eight weather parameters:

- Day
- Pressure
- Dew Point
- Humidity
- Cloud Cover
- Sunshine
- Wind Direction
- Wind Speed

## Model Evaluation

The model was evaluated using accuracy, cross-validation and ROC-AUC score.

| Evaluation Metric | Score |
|---|---:|
| Accuracy | 80.85% |
| Cross-validation Mean | 79.19% |
| ROC-AUC Score | 0.842 |

These are the results recorded during model evaluation in the notebook.

## Weather API Integration

The project uses the Open-Meteo API to retrieve weather information.

The API integration includes:

- Converting city names into geographical coordinates
- Fetching current weather information
- Retrieving a 7-day weather forecast
- Extracting the required weather parameters for prediction

The retrieved weather data is passed to the trained model to generate rainfall predictions.

## Running the Project Locally

**1. Clone the repository**

```bash
git clone https://github.com/gagangoswami0512/rainfall-predictor.git
```

**2. Navigate to the project directory**

```bash
cd rainfall-predictor
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

```bash
source .venv/bin/activate
```

**5. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**6. Run the Streamlit application**

```bash
streamlit run frontend.py
```

Open the application at:

`http://localhost:8501`

## Running the Project Using Docker

The application is also Dockerized, making it easier to build and run without manually setting up the Python environment.

**1. Build the Docker image**

```bash
docker build -t rainfall-prediction .
```

**2. Run the Docker container**

```bash
docker run -d -p 8501:8501 --name rainfall-app rainfall-prediction
```

**3. Open the application**

`http://localhost:8501`

### Useful Docker Commands

```bash
docker ps
docker logs rainfall-app
docker stop rainfall-app
docker start rainfall-app
```

Running Using run.sh

A startup script (run.sh) is also provided to simplify the process. It starts the Docker container and automatically opens the application in the browser.

Run:

bash run.sh

## Limitations

This project was developed for learning and experimentation with Machine Learning, weather API integration and Docker.

The model is trained on a limited dataset, and its training location and measurement definitions are not fully established. Therefore, predictions should not be considered reliable real-world weather forecasts.

## Author

**Gagan Goswami**

B.Tech CSE (AI & Data Science)

GitHub: https://github.com/gagangoswami0512

## Acknowledgement

This project helped me gain practical experience in Machine Learning, working with external APIs, building a Streamlit application and using Docker for containerization.
