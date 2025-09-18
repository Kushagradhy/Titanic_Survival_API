Titanic Survival Prediction API

A FastAPI-based machine learning API that predicts whether a Titanic
passenger would survive based on their details.
The model is a trained RandomForest pipeline
(best_model_RandomForest.pkl) with preprocessing included.

------------------------------------------------------------------------

🚀 Features

-   REST API built with FastAPI
-   ML pipeline using scikit-learn
-   Prediction endpoint with survival probability
-   Interactive API docs at /docs

------------------------------------------------------------------------

📦 Installation & Setup

1. Clone the repository

    git clone https://github.com/yourusername/titanic-api.git
    cd titanic-api

2. Install dependencies

Make sure you have Python 3.9+ installed.

    pip install -r requirements.txt

3. Run locally

    uvicorn main:app --reload

The API will be available at:

    http://127.0.0.1:8000

4. Run with Docker

If you prefer Docker:

    docker build -t titanic-api .
    docker run -d -p 8000:8000 --name titanic-api titanic-api

------------------------------------------------------------------------

📖 API Endpoints

GET /

Health check endpoint.

Response

    { "message": "Titanic Survival Prediction API is running!" }

------------------------------------------------------------------------

POST /predict

Predict Titanic survival based on passenger details.

Request body (JSON):

    {
      "Pclass": 3,
      "Sex": "male",
      "Age": 22,
      "SibSp": 1,
      "Parch": 0,
      "Fare": 7.25,
      "Embarked": "S",
      "Title": "Mr"
    }

Response:

    {
      "prediction": 0,
      "survival_probability": 0.18
    }

-   prediction: 1 = survived, 0 = did not survive
-   survival_probability: model confidence (if available)

------------------------------------------------------------------------

📂 Project Structure

    .
    ├── main.py                  # FastAPI application
    ├── best_model_RandomForest.pkl  # Trained ML pipeline
    ├── requirements.txt         # Dependencies
    ├── Dockerfile               # Containerization
    └── README.md                # Documentation

------------------------------------------------------------------------

🌐 Interactive API Docs

Once running, open: - Swagger UI → http://127.0.0.1:8000/docs
- ReDoc → http://127.0.0.1:8000/redoc

------------------------------------------------------------------------

📜 License

MIT License – feel free to use and modify.
