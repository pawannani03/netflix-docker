
from flask import Flask, render_template, jsonify

app = Flask(__name__)

movies = [
    {
        "id": 1,
        "title": "Stranger Things",
        "category": "Series",
        "description": "A mysterious town, supernatural events, and unexpected adventures.",
        "genre": "Sci-Fi"
    },
    {
        "id": 2,
        "title": "Baahubali",
        "category": "Movie",
        "description": "An epic Indian historical action and adventure story.",
        "genre": "Action"
    },
    {
        "id": 3,
        "title": "Money Heist",
        "category": "Series",
        "description": "A criminal mastermind plans an extraordinary heist.",
        "genre": "Crime"
    },
    {
        "id": 4,
        "title": "Wednesday",
        "category": "Series",
        "description": "A dark mystery unfolds at Nevermore Academy.",
        "genre": "Mystery"
    },
    {
        "id": 5,
        "title": "The Witcher",
        "category": "Series",
        "description": "A monster hunter navigates a dangerous fantasy world.",
        "genre": "Fantasy"
    },
    {
        "id": 6,
        "title": "Extraction",
        "category": "Movie",
        "description": "An action-packed rescue mission.",
        "genre": "Action"
    }
]


@app.route("/")
def home():
    return render_template("index.html", movies=movies)


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Netflix Clone",
        "version": "1.0"
    }), 200


@app.route("/api/movies")
def get_movies():
    return jsonify(movies)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
