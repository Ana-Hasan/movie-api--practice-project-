from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///movies.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Movie(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    director = db.Column(db.String(100), nullable=False)
    genre = db.Column(db.String(50), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    rating = db.Column(db.Float, nullable=False)
    watched = db.Column(db.Boolean, default=False)


with app.app_context():
    db.create_all()


@app.route("/movies", methods=["POST"])
def add_movie():
    data = request.get_json()

    new_movie = Movie(
        title=data["title"],
        director=data["director"],
        genre=data["genre"],
        year=data["year"],
        rating=data["rating"]
    )

    db.session.add(new_movie)
    db.session.commit()

    return jsonify({
        "message": "Movie created successfully!"
    }), 201


@app.route("/movies", methods=["GET"])
def get_movies():
    movies = Movie.query.all()

    movie_list = []

    for movie in movies:
        movie_list.append({
            "id": movie.id,
            "title": movie.title,
            "director": movie.director,
            "genre": movie.genre,
            "year": movie.year,
            "rating": movie.rating,
            "watched": movie.watched
        })

    return jsonify(movie_list)

@app.route("/movies/<int:id>", methods=["PUT"])
def update_movie(id):

    movie = Movie.query.get(id)

    if movie is None:
        return jsonify({
            "error": "Movie not found"
        }), 404

    data = request.get_json()

    movie.title = data.get("title", movie.title)
    movie.director = data.get("director", movie.director)
    movie.genre = data.get("genre", movie.genre)
    movie.year = data.get("year", movie.year)
    movie.rating = data.get("rating", movie.rating)
    movie.watched = data.get("watched", movie.watched)

    db.session.commit()

    return jsonify({
        "message": "Movie updated successfully!"
    })

@app.route("/movies/<int:id>", methods=["DELETE"])
def delete_movie(id):

    movie = Movie.query.get(id)

    if movie is None:
        return jsonify({
            "error": "Movie not found"
        }), 404

    db.session.delete(movie)
    db.session.commit()

    return jsonify({
        "message": "Movie deleted successfully!"
    })


@app.route("/movies/<int:id>", methods=["GET"])
def get_movie(id):
    movie = Movie.query.get(id)

    if movie is None:
        return jsonify({
            "error": "Movie not found"
        }), 404

    return jsonify({
        "id": movie.id,
        "title": movie.title,
        "director": movie.director,
        "genre": movie.genre,
        "year": movie.year,
        "rating": movie.rating,
        "watched": movie.watched
    })


if __name__ == "__main__":
    app.run(debug=True)