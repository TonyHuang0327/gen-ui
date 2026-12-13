from fastapi import FastAPI, HTTPException
import json
from schemas import GenerationCreate
from generations import save_generation, get_generation, create_table
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_table()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/api/health")
def health():
    return {"ok": True}

@app.get("/api/generations/{id}")
def read_generation(id: int):
    generation = get_generation(id)
    if generation is None:
        raise HTTPException(status_code=404, detail="Generation not found")

    generation_id, prompt, ui_page_json = generation
    return {
        "id": generation_id,
        "prompt": prompt,
        "ui_page": json.loads(ui_page_json),
    }

@app.post("/api/generations", status_code=201)
def create_generation(request: GenerationCreate):
    generation_id = save_generation(request.prompt, request.ui_page)
    return {"id": generation_id}