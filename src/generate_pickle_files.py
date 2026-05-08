"""
Generate the scaler, encoder, and model pickle files needed for the Flask API.
Loads the employee data, trains the model components, and saves them to the models/ directory.
Run this once to generate the required .pkl files: python src/generate_pickle_files.py
"""

import pandas as pd
import pickle
import json
import os
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

# Determine paths relative to project root
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.join(SCRIPT_DIR, '..')
MODELS_DIR = os.path.join(PROJECT_ROOT, 'models')
DATA_DIR = os.path.join(PROJECT_ROOT, 'data')

os.makedirs(MODELS_DIR, exist_ok=True)

print("=" * 70)
print("GENERATING REQUIRED PICKLE FILES")
print("=" * 70)

# Load the data
print("\n1. Loading data...")
data_path = os.path.join(DATA_DIR, 'Extended_Employee_Performance_and_Productivity_Data.csv')
if not os.path.exists(data_path):
    print(f"   Data file not found at {data_path}")
    print("   Download it from Kaggle and place it in the data/ directory.")
    print("   Alternatively, you can use the existing pkl files in models/ if available.")
    exit(1)

new_data = pd.read_csv(data_path)
print(f"   Loaded {len(new_data)} employee records")

# Prepare data
print("\n2. Preparing data...")
data_for_new_target = new_data.drop(columns=['Employee_ID', 'Hire_Date']).copy()
X_new_target = data_for_new_target.drop(columns=['Performance_Score'])
y_new_target = data_for_new_target['Performance_Score']

categorical_features = list(X_new_target.select_dtypes(include=['object']).columns)
numerical_features = list(X_new_target.select_dtypes(include=['int64', 'float64']).columns)
print(f"   Categorical features: {categorical_features}")
print(f"   Numerical features: {numerical_features}")

# Fit and save encoder
print("\n3. Saving OneHotEncoder...")
encoder = OneHotEncoder(sparse_output=False, handle_unknown='ignore')
encoder.fit(X_new_target[categorical_features])

with open(os.path.join(MODELS_DIR, 'encoder.pkl'), 'wb') as file:
    pickle.dump(encoder, file)
print("   encoder.pkl saved successfully")

# Fit and save scaler
print("\n4. Saving StandardScaler...")
scaler = StandardScaler()
scaler.fit(X_new_target[numerical_features])

with open(os.path.join(MODELS_DIR, 'scaler.pkl'), 'wb') as file:
    pickle.dump(scaler, file)
print("   scaler.pkl saved successfully")

# Save feature metadata
print("\n5. Saving feature metadata...")
metadata = {
    'numerical_features': numerical_features,
    'categorical_features': categorical_features,
    'all_features': numerical_features + categorical_features
}

with open(os.path.join(MODELS_DIR, 'feature_metadata.json'), 'w') as file:
    json.dump(metadata, file, indent=2)
print("   feature_metadata.json saved successfully")

# Train and save model (if it doesn't exist)
model_path = os.path.join(MODELS_DIR, 'random_forest_regressor_model.pkl')
try:
    with open(model_path, 'rb') as file:
        model = pickle.load(file)
    print("\n6. random_forest_regressor_model.pkl already exists")
except FileNotFoundError:
    print("\n6. Training RandomForestRegressor...")
    # Encode and scale features
    encoded_features = encoder.transform(X_new_target[categorical_features])
    scaled_features = scaler.transform(X_new_target[numerical_features])
    
    encoded_df = pd.DataFrame(encoded_features, index=X_new_target.index)
    scaled_df = pd.DataFrame(scaled_features, columns=numerical_features, index=X_new_target.index)
    
    X_preprocessed = pd.concat([scaled_df, encoded_df], axis=1)
    
    # Split and train
    X_train, X_test, y_train, y_test = train_test_split(
        X_preprocessed, y_new_target, test_size=0.2, random_state=42
    )
    
    model = RandomForestRegressor(random_state=42)
    model.fit(X_train, y_train)
    
    with open(model_path, 'wb') as file:
        pickle.dump(model, file)
    print("   random_forest_regressor_model.pkl saved successfully")

print("\n" + "=" * 70)
print("ALL PICKLE FILES GENERATED SUCCESSFULLY!")
print("=" * 70)
print(f"\nFiles created in {MODELS_DIR}/:")
print("   - encoder.pkl")
print("   - scaler.pkl")
print("   - feature_metadata.json")
print("   - random_forest_regressor_model.pkl")
print("\nNow you can run: cd src && python app.py")
