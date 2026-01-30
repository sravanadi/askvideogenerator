from fastapi import FastAPI
from .routes import scripts

app = FastAPI()

app.include_router(scripts.router)

@app.get("/health")
async def health_check():
    return {"status": "ok"}
