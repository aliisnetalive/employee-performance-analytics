# Employee Performance Analytics

An AI-powered employee performance prediction system built as part of the **NOVAERP HR module**. Uses a **Random Forest Regressor** to predict employee performance scores based on HR data, served through a Flask REST API with a web dashboard for interactive use.

## How It Works

1. **Data Processing**: Employee data (demographics, job details, satisfaction scores) is preprocessed using `StandardScaler` for numerical features and `OneHotEncoder` for categorical features
2. **Model**: A `RandomForestRegressor` trained on the Extended Employee Performance and Productivity dataset predicts a continuous `Performance_Score` (0-5 scale)
3. **Rating System**: Predicted scores are mapped to ratings: Excellent (4.5+), Very Good (4.0+), Good (3.5+), Satisfactory (3.0+), Needs Improvement (<3.0)
4. **API**: Flask serves predictions via `/predict` (single) and `/predict-batch` (multiple) endpoints, designed for integration with the NOVAERP .NET backend
5. **Dashboard**: An HTML dashboard (`dashboard.html`) provides a UI for HR staff to input employee data and view predictions

## Project Structure

```
employee-performance-analytics/
├── src/
│   ├── app.py                        # Flask API server with /predict and /predict-batch endpoints
│   ├── dashboard.html                # Web dashboard for interactive predictions
│   ├── generate_pickle_files.py      # Script to train model and generate .pkl files
│   ├── run_server.py                 # Server launcher with health checks
│   └── run_python.bat                # Windows batch launcher
├── models/
│   ├── random_forest_regressor_model.pkl  # Trained RandomForest model
│   ├── scaler.pkl                         # Fitted StandardScaler
│   ├── encoder.pkl                        # Fitted OneHotEncoder
│   └── feature_metadata.json              # Feature names and types
├── notebook/
│   └── Employee_Performance_for_HR_Analytics.ipynb  # Full EDA and model development
├── data/
│   ├── sample_employees.csv          # Sample employee data for testing
│   ├── backend_sample_employees.csv  # Sample data for .NET backend integration
│   └── sample_requests.json          # Example API request payloads
├── docs/
│   ├── api_spec.yaml                 # OpenAPI 3.0 specification
│   ├── API_CONTRACT.md               # Detailed API contract documentation
│   ├── .NET_BACKEND_INTEGRATION_GUIDE.md  # Guide for .NET backend developers
│   └── QUICK_REFERENCE.md            # Quick reference for API usage
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

```bash
# Clone the repository
git clone https://github.com/aliisnetalive/employee-performance-analytics.git
cd employee-performance-analytics

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

## Usage

### Running the API Server

```bash
# Option 1: Direct
cd src
python app.py

# Option 2: Using the launcher
cd src
python run_server.py
```

The server starts on `http://0.0.0.0:5000`.

### Opening the Dashboard

Open `src/dashboard.html` in your browser. It connects to the Flask API for predictions.

### API Endpoints

#### `GET /health`
Health check endpoint.

#### `POST /predict`
Predict performance for a single employee.

**Request Body:**
```json
{
  "employee": {
    "Department": "IT",
    "Gender": "Male",
    "Age": 35,
    "Job_Title": "Developer",
    "Years_At_Company": 5,
    "Monthly_Salary": 7000,
    "Work_Hours_Per_Week": 40,
    "Projects_Handled": 15,
    "Overtime_Hours": 5,
    "Sick_Days": 2,
    "Remote_Work_Frequency": 50,
    "Team_Size": 8,
    "Training_Hours": 30,
    "Promotions": 1,
    "Employee_Satisfaction_Score": 3.5,
    "Resigned": false,
    "Education_Level": "Bachelor"
  }
}
```

**Response:**
```json
{
  "performance_score": 3.42,
  "rating": "Good"
}
```

#### `POST /predict-batch`
Predict performance for multiple employees at once.

**Request Body:**
```json
{
  "employees": [
    {"Department": "IT", "Gender": "Male", "Age": 35, ...},
    {"Department": "HR", "Gender": "Female", "Age": 28, ...}
  ]
}
```

**Response:**
```json
{
  "predictions": [
    {"performance_score": 3.42, "rating": "Good"},
    {"performance_score": 4.15, "rating": "Very Good"}
  ]
}
```

### Regenerating Model Files

If you need to retrain the model (e.g., with updated data):

1. Download the `Extended_Employee_Performance_and_Productivity_Data.csv` dataset from Kaggle
2. Place it in the `data/` directory
3. Run:

```bash
python src/generate_pickle_files.py
```

This will regenerate `encoder.pkl`, `scaler.pkl`, `feature_metadata.json`, and `random_forest_regressor_model.pkl` in the `models/` directory.

## Model Details

| Component | Value |
|-----------|-------|
| Model Type | RandomForestRegressor |
| Target Variable | Performance_Score (continuous, 0-5) |
| Numerical Features | Age, Years_At_Company, Monthly_Salary, Work_Hours_Per_Week, Projects_Handled, Overtime_Hours, Sick_Days, Remote_Work_Frequency, Team_Size, Training_Hours, Promotions, Employee_Satisfaction_Score |
| Categorical Features | Department, Gender, Job_Title, Education_Level |
| Preprocessing | StandardScaler (numerical) + OneHotEncoder (categorical) |
| Train/Test Split | 80/20, random_state=42 |
| Metric | RMSE (RandomForest outperforms Linear Regression) |

## Key Features

- **Feature Importance Analysis**: The top features driving performance predictions include Employee_Satisfaction_Score, Monthly_Salary, and Years_At_Company
- **Batch Processing**: Supports batch predictions for multiple employees via the `/predict-batch` endpoint
- **CORS Enabled**: The API supports cross-origin requests for integration with the web dashboard and .NET backend
- **Graceful Error Handling**: Comprehensive input validation and error messages for malformed requests
- **Interactive Dashboard**: HTML-based dashboard with Excel import support for bulk predictions

## Technologies

- **Python 3.10+**
- **Flask + flask-cors** — REST API framework with CORS support
- **scikit-learn** — RandomForestRegressor, StandardScaler, OneHotEncoder
- **Pandas / NumPy** — Data manipulation and numerical operations
- **Matplotlib / Seaborn** — EDA visualizations (in notebook)
- **Pickle** — Model serialization for deployment

## Part of NOVAERP

This project is part of the **NOVAERP** HR module, designed to integrate with the broader Egyptian ERP system. The Flask API is designed to be called from a .NET backend, with comprehensive integration documentation provided in the `docs/` directory.

## Dataset

The model is trained on the [Extended Employee Performance and Productivity Data](https://www.kaggle.com/datasets/) dataset from Kaggle, containing employee records with features spanning demographics, job characteristics, and satisfaction metrics.
