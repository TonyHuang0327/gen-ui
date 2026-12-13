from pydantic import BaseModel

class GenerationCreate(BaseModel):
    prompt: str
    ui_page: dict[str, object]