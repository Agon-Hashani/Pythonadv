+from fastapi import FastAPI, HTTPException
from typing import List
import database
import models
from models import Movi, MoviCreate

app = FastAPI()

@app.get('/')
def read_root():
    return {"Message": "Welcom to the movies CRUD API"}

@app.get('/movies/', response_model = List[Movie])
def read_movies():
    return database.read_movie()

@app.get('/movies/movie_id}', response_model = Movie)
def read_movies(movie_id):
    movie = database.read_movie(movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return database.read_movie()