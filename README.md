

# DiaPredict – AI-Powered Diabetes Prediction API

**A Machine Learning-Based Diabetes Classification System Using FastAPI**

Developed by **Shabib Turi**

DiaPredict is a machine learning-powered REST API developed using FastAPI that predicts diabetes classification based on patient health information. The application integrates a trained Random Forest Classifier with a saved Min-Max Scaler to process patient data and generate prediction results in JSON format.

The project demonstrates the practical integration of machine learning and modern backend API development.

## Key Features

- Random Forest-based diabetes classification.
- FastAPI REST API implementation.
- Pre-trained machine learning model integration.
- Min-Max Scaling for input preprocessing.
- Pydantic-based data validation.
- JSON-based prediction responses.
- API health monitoring.
- Model information endpoint.
- Input validation and error handling.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | REST API development |
| Uvicorn | ASGI server |
| Scikit-learn | Machine learning |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Joblib | Model loading |
| Pydantic | Input validation |
| Git | Version control |
| GitHub | Repository hosting |

## Project Structure

```text
DiaPredict/
│
├── app/
│   ├── __init__.py
│   ├── diabpredict.py
│   ├── model_loader.py
│   ├── schemas.py
│   └── test_api.py
│
├── models/
│   ├── diabetes_model_randomForest.pkl
│   └── scaler.pkl
│
├── screenshots/
│   ├── 01_app_start.png
│   ├── 02_welcome.png
│   ├── 03_health.png
│   ├── 04_model_info.png
│   ├── 05_no_diabetes.png
│   ├── 06_diabetes_detected.png
│   ├── 07_invalid_bmi.png
│   └── 08_missing_value.png
│
├── .gitignore
└── requirements.txt
```

## Machine Learning Model

DiaPredict uses a trained Random Forest Classifier for binary diabetes classification.

| Component | Details |
|---|---|
| Algorithm | Random Forest Classifier |
| Problem Type | Binary Classification |
| Input Features | 15 |
| Preprocessing | Min-Max Scaling |
| Model File | `diabetes_model_randomForest.pkl` |
| Scaler File | `scaler.pkl` |

### Prediction Classes

- **0 – No Diabetes**
- **1 – Diabetes**

The saved Min-Max Scaler transforms incoming patient data using the same preprocessing approach applied during model training.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
cd DiaPredict
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the FastAPI Application

```bash
python -m uvicorn app.diabpredict:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

### Interactive API Documentation

FastAPI automatically provides interactive API documentation.

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | API health status |
| GET | `/model` | Machine learning model information |
| POST | `/predict` | Diabetes prediction |

### Prediction Input Features

The `/predict` endpoint accepts 15 patient health parameters:

1. Age
2. Sex
3. BMI
4. Systolic Blood Pressure
5. Diastolic Blood Pressure
6. Fasting Glucose
7. HbA1c
8. Fasting Insulin
9. Total Cholesterol
10. HDL
11. LDL
12. Triglycerides
13. Smoking Status
14. Physical Activity
15. Family History of Diabetes

Incoming data is validated, scaled, and passed to the trained Random Forest model to generate a classification result.

## Application Screenshots

The following screenshots demonstrate the application's execution, API functionality, prediction results, and input validation.

### 1. Application Startup

![Application Startup](screenshots/01_app_start.png)

### 2. Welcome Endpoint

![Welcome Endpoint](screenshots/02_welcome.png)

### 3. API Health Check

![Health Check](screenshots/03_health.png)

### 4. Model Information

![Model Information](screenshots/04_model_info.png)

### 5. Prediction Results

**No Diabetes Prediction**

![No Diabetes](screenshots/05_no_diabetes.png)

**Diabetes Detected**

![Diabetes Detected](screenshots/06_diabetes_detected.png)

### 6. Input Validation Testing

**Invalid BMI Input**

![Invalid BMI](screenshots/07_invalid_bmi.png)

**Missing Required Input**

![Missing Input](screenshots/08_missing_value.png)

## Testing and Validation

The API was tested locally using PowerShell `curl.exe` commands.

Testing covered:

- Application startup.
- Welcome endpoint.
- API health check.
- Model information retrieval.
- No Diabetes prediction.
- Diabetes prediction.
- Invalid BMI validation.
- Missing required field validation.

Pydantic schemas validate incoming patient information. Invalid requests receive HTTP 422 responses where the corresponding validation constraints are defined.

## Version Control

Git is used to track project changes and maintain version history. The repository includes application source code, trained model files, preprocessing components, testing files, and screenshots.

## Disclaimer

DiaPredict is an educational machine learning project developed to demonstrate diabetes classification through a REST API. Its predictions should not be considered a substitute for professional medical diagnosis, advice, or treatment.

---

**Developed by Shabib Turi**

*DiaPredict – AI-Powered Diabetes Prediction API*
