from dataclasses import dataclass
from typing import List, Optional
import random
from .lexicon_ps import THEMES, GENRES, RHYMES, FILLERS


@dataclass
class GenerationRequest:
    theme: str = "love"
    genre: str = "غزل"
    style: Optional[str] = None
    lines: int = 4
    rhyme: Optional[str] = None
    seed: Optional[int] = None


def generate_title(theme: str, genre: str) -> str:
    return f"{genre} د {theme}"


def pick_words(theme: str) -> List[str]:
    base = THEMES.get(theme, [])
    if not base:
        # flatten all
        base = sum(THEMES.values(), [])
    return random.sample(base, min(len(base), 4)) if base else ["کلمه", "زړه"]


def rhyme_word(rhyme: Optional[str]) -> str:
    r = rhyme or random.choice(RHYMES)
    return f"{random.choice(FILLERS)}{r}"


def craft_line(words: List[str], rhyme: Optional[str]) -> str:
    k = 2 if len(words) >= 2 else len(words)
    chunk = " ".join(random.sample(words, k=k))
    tail = rhyme_word(rhyme)
    return f"{chunk} {tail}"


def generate_poem(req: GenerationRequest) -> dict:
    if req.seed is not None:
        random.seed(req.seed)
    words = pick_words(req.theme)
    lines = [craft_line(words, req.rhyme) for _ in range(req.lines)]
    title = generate_title(req.theme, req.genre)
    body = "\n".join(lines)
    return {"title": title, "body": body}
