from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from ..deps import get_db_session
from ..models import Poem, PoemCreate, PoemRead

router = APIRouter()


@router.get("/poems", response_model=List[PoemRead], tags=["poems"])
def list_poems(
    offset: int = 0,
    limit: int = Query(50, ge=1, le=200),
    session: Session = Depends(get_db_session),
):
    res = session.exec(select(Poem).offset(offset).limit(limit)).all()
    return res


@router.get("/poems/{poem_id}", response_model=PoemRead, tags=["poems"])
def get_poem(poem_id: int, session: Session = Depends(get_db_session)):
    poem = session.get(Poem, poem_id)
    if not poem:
        raise HTTPException(status_code=404, detail="Poem not found")
    return poem


@router.post("/poems", response_model=PoemRead, status_code=201, tags=["poems"])
def create_poem(payload: PoemCreate, session: Session = Depends(get_db_session)):
    poem = Poem(**payload.model_dump())
    session.add(poem)
    session.commit()
    session.refresh(poem)
    return poem
