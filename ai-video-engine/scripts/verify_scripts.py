import sys
import os

# Add backend directory to sys.path to allow imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../backend")))

from app.services.script_service import load_script

def verify_scripts():
    genres = ["motivational", "horror", "documentary"]
    print("Starting Script Validation...")
    
    for genre in genres:
        try:
            print(f"\nValidating genre: {genre}")
            script = load_script(genre)
            print(f"✅ Success: Loaded '{script.title}' with {len(script.scenes)} scenes.")
        except Exception as e:
            print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    verify_scripts()
