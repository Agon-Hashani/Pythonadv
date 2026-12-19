from turtledemo.sorting_animate import instructions1

from docutils.nodes import description, status
from fastapi import APIRouter, HTTPException
from unicodedata import category

from ..models.recipe import Recipe, RecipeCreate
from typing import List
from database import get_db_conn

router = APIRouter()

def category_exists(category_id: int) -> bool:
    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.execute("select 1 from categories where id = ?", (category_id,))
    result = cursor.fetchone()
    conn.close()
    return result is not None

@router.get("/recipes/", response_model=List[Recipe])
def get_recipes(cuisine: str = None, difficulty: str = None):
    conn = get_db_conn()
    cursor = conn.cursor()
    query = "select * from recipes where 1 = 1"
    params = []

    if cuisine:
        query += " and cuisine = ?"
        params.append(cuisine)
    if difficulty:
        query += " and difficulty = ?"
        params.append(difficulty)

    cursor.execute(query, params)
    recipes = cursor.fetchall()
    conn.close()
    return [Recipe(id = row[0], name = row[1], description = row[2], ingredients = row[3],
                   instructions = row[4], cuisine = row[5], difficulty = row[6], category_id = row[7]) for row in recipes]

@router.post("/recipes/", response_model=Recipe)
def create_recipe(recipe: RecipeCreate):
    if not category_exists(recipe.category_id):
        raise HTTPException(status_code = 400, detail = "Category does not exist")
    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.execute('''insert into recipes (name, description, ingredients, instructions, cuisine,  difficulty, category_id)
                   values (?, ?, ?, ?, ?, ?, ?)''', (recipe.name, recipe.description,recipe.ingredients,
                                                     recipe.instructions,recipe.cuisine,recipe.difficulty, recipe.category_id))
    conn.commit()
    recipe_id = cursor.lastrowid
    conn.close()
    return Recipe(id = recipe_id, name = recipe.name, description = recipe.description, ingredients = recipe.ingredients,
                instructions = recipe.instructions, cuisine = recipe.cuisine, difficulty =  recipe.difficulty,
                category_id = recipe.category_id)

@router.put("/recipes/{recipe_id}", response_model=Recipe)
def update_recipe(recipe_id: int, recipe: RecipeCreate):
    if not category_exists(recipe.category_id):
        raise HTTPException(status_code=400, detail="Category does not exist")

    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE recipes SET name = ?, description = ?, ingredients = ?, instructions = ?, cuisine = ?, difficulty = ?, category_id = ? WHERE id = ?",
        (recipe.name, recipe.description, recipe.ingredients, recipe.instructions,
         recipe.cuisine, recipe.difficulty, recipe.category_id, recipe_id))
    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Recipe not found")
    conn.commit()
    conn.close()

    return Recipe(id=recipe_id, name=recipe.name, description=recipe.description,
                  ingredients=recipe.ingredients, instructions=recipe.instructions,
                  cuisine=recipe.cuisine, difficulty=recipe.difficulty, category_id=recipe.category_id)


@router.delete("/recipes/{recipe_id}", response_model=dict)
def delete_recipe(recipe_id: int):
    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM recipes WHERE id = ?", (recipe_id,))
    if cursor.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Recipe not found")
    conn.commit()
    conn.close()

    return {"detail": "Recipe deleted"}