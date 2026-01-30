from fastapi import APIRouter, HTTPException
from ..services.script_service import load_script

router = APIRouter(prefix="/scripts", tags=["scripts"])

@router.get("/{genre}")
async def get_script(genre: str):
    """
    Fetch a validated video script by genre.
    """
    try:
        script = load_script(genre)
        return script
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail=f"Script not found for genre: {genre}")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="An internal server error occurred.")
