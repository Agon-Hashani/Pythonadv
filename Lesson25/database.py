import sqlite3
from  models import Movie, MovieCreate


def create_conn():
    connection = sqlite3.connect("movies.db")
    connection.row_factory = sqlite3.Row
    return connection

def create_table():
    conn = create_conn()
    cursors = conn.cursor()
    cursors.execute('''
        create table if not exists movies(
            id integer primary key autoincrement,
            title text not null,
            director text not null
        )
    ''')
    conn.commit()
    conn.close()

create_table()

def create_movie(movie: MovieCreate) -> int:
    conn = create_conn()
    cursors = conn.cursor()
    cursors.execute("insert into movies (title, director) values (?, ?", (movie.title, movie.director))
    conn.commit()
    movie_id = cursors.lastrowid
    conn.close()
    return movie_id

def read_movies():
    conn = create_conn()
    cursors = conn.cursor()
    cursors.execute("select * from movies")
    rows = cursors.fetchall()
    conn.close()
    movies = [Movie(id = row[0], title = row[1], director = [2]) for row in rows]
    return movies

def read_movie(movi_id: int):
    conn = create_conn()
    cursors = conn.cursor()
    cursors.execute("select * from movies where id = ?", (movi_id,))
    row = cursors.fetchone()
    conn.close()
    if row is None:
        return None
    return Movie(id = row["id"], title = row["title"], director = ["director"])

def update_movie(movie_id: int) -> bool:
    conn = create_conn()
    cursors = conn.cursor()

    cursors.execute("update movies ste title = ?, director = ? where id = ?", (movie.title, movie.director, movie_id))
    conn.commit()
    update = cursors.rowcount
    conn.close()
    return update > 0

def delete_movie(movie_id: int) -> bool:
    conn = create_conn()
    cursors = conn.cursor()
    cursors.execute("delete from movies where id = ?", (movie_id,))
    conn.commit()
    delete = cursors.rowcount
    conn.close()
    return delete > 0