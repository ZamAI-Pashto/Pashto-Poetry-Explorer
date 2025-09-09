from datetime import datetime
from typing import Optional, List
from sqlmodel import SQLModel, Field, Relationship


class Poet(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    bio: Optional[str] = None
    era: Optional[str] = None
    poems: List["Poem"] = Relationship(back_populates="poet")


class Category(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True, unique=True)
    slug: str = Field(index=True, unique=True)
    description: Optional[str] = None
    poems: List["Poem"] = Relationship(back_populates="category")


class PoemBase(SQLModel):
    title: str
    body: str


class Poem(PoemBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    poet_id: Optional[int] = Field(default=None, foreign_key="poet.id")
    category_id: Optional[int] = Field(default=None, foreign_key="category.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    poet: Optional[Poet] = Relationship(back_populates="poems")
    category: Optional[Category] = Relationship(back_populates="poems")


class PoemCreate(PoemBase):
    poet_id: Optional[int] = None
    category_id: Optional[int] = None


class PoemRead(PoemBase):
    id: int
    poet_id: Optional[int] = None
    category_id: Optional[int] = None
    created_at: datetime
