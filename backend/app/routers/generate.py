import os
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from ..poetry_generator.simple_generator import GenerationRequest, generate_poem

try:
    from openai import OpenAI
except Exception:  # optional dep
    OpenAI = None

router = APIRouter()


class GenerateIn(BaseModel):
    theme: str = Field(default="love")
    genre: str = Field(default="غزل")
    style: str | None = None
    lines: int = Field(default=4, ge=2, le=20)
    rhyme: str | None = None
    use_openai: bool = False
    seed: int | None = None


def generate_with_openai(payload: GenerateIn) -> dict:
    if OpenAI is None:
        raise HTTPException(status_code=400, detail="OpenAI SDK not installed.")
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=400, detail="Missing OPENAI_API_KEY.")
    client = OpenAI(api_key=api_key)
    sys = "You are a Pashto poet. Generate concise, beautiful Pashto poetry only."
    user = f"Generate a {payload.genre} on theme '{payload.theme}'"
    if payload.style:
        user += f" in the style of {payload.style}"
    user += f" with {payload.lines} lines. End lines with gentle rhyme."
    resp = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        messages=[{"role": "system", "content": sys}, {"role": "user", "content": user}],
        temperature=0.9,
        max_tokens=200,
    )
    text = resp.choices[0].message.content.strip()
    title = f"{payload.genre} د {payload.theme}"
    return {"title": title, "body": text}


@router.post("/generate", tags=["generator"])
def generate(payload: GenerateIn):
    if payload.use_openai:
        return generate_with_openai(payload)
    req = GenerationRequest(
        theme=payload.theme,
        genre=payload.genre,
        style=payload.style,
        lines=payload.lines,
        rhyme=payload.rhyme,
        seed=payload.seed,
    )
    return generate_poem(req)
