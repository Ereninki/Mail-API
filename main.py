from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_headers=["*"],
    allow_origins=["*"],
    allow_methods=["*"]
)

app.get("/")
async def health():
    return {"health": "OK"}

if __name__ == "__main__":
    uvicorn.run(app)