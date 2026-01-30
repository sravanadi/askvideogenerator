from pydantic import BaseModel
from typing import List

class Scene(BaseModel):
    text: str
    duration: int
    visual_prompt: str
    voice_style: str

class VideoScript(BaseModel):
    genre: str
    title: str
    scenes: List[Scene]
