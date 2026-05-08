import subprocess
import sys
import os

def run_server():
    """Start the Flask API server with friendly output."""
    
    print("\n" + "=" * 70)
    print("EMPLOYEE PERFORMANCE ANALYTICS API")
    print("=" * 70 + "\n")
    
    # Check if model files exist
    models_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'models')
    required_files = [
        os.path.join(models_dir, "random_forest_regressor_model.pkl"),
        os.path.join(models_dir, "scaler.pkl"),
        os.path.join(models_dir, "encoder.pkl"),
    ]
    
    for f in required_files:
        if not os.path.exists(f):
            print(f"ERROR: {os.path.basename(f)} not found in models/ directory!")
            print("   Run 'python src/generate_pickle_files.py' first to create required files.")
            sys.exit(1)
    
    print("Model files loaded successfully")
    print("Starting Flask server...\n")
    
    try:
        subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "app.py")], check=False)
    except KeyboardInterrupt:
        print("\n\nServer stopped gracefully")
    except Exception as e:
        print(f"Error running server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_server()
