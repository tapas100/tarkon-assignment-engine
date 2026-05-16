from fastapi import FastAPI
from pydantic import BaseModel
from typing import Literal

app = FastAPI(title="Tarkon Assignment Engine", version="0.1.0")


class GenerateRequest(BaseModel):
    topic: str
    difficulty: Literal["easy", "medium", "hard"] = "medium"
    question_count: int = 5
    question_types: list[str] = ["mcq", "short_answer"]
    student_id: str | None = None


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "service": "tarkon-assignment-engine"}


@app.post("/generate")
async def generate(req: GenerateRequest) -> dict:
    raise NotImplementedError("Assignment engine not yet implemented")
