from pydantic import BaseModel
from typing import Optional

class RecipeBase(BaseModel):
    name: str
    descriptions: Optional[str] = None
    ingredients: str
    instructions: str
    cuisine: str
    difficulty: str
    category_id: Optional[str] = None

class RecipeCreate(RecipeBase):
    pass

class Recipe(RecipeBase):
    id: int