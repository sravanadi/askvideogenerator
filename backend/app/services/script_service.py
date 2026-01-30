import json
import os
from ..schemas.scene_schema import VideoScript

# Construct path relative to this file
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../"))
SCRIPTS_DIR = os.path.join(PROJECT_ROOT, "ai-video-engine/scripts")

def load_script(genre: str) -> VideoScript:
    """
    Loads a script JSON file by genre name and validates it using the VideoScript schema.
    """
    file_path = os.path.join(SCRIPTS_DIR, f"{genre}.json")
    
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Script for genre '{genre}' not found at {file_path}")
    
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)
        
        # Validates and parses the dictionary into a VideoScript object
        script = VideoScript(**data)
        return script
    
    except Exception as e:
        raise ValueError(f"Validation failed for genre '{genre}': {str(e)}")
