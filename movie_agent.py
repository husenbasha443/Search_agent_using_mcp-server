import json
from pathlib import Path
import requests
import os
from dotenv import load_dotenv
load_dotenv()


class MovieAgent:
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.movies = self._load_movies()
        self.api_key = os.getenv("OMDB_API_KEY")

    def _load_movies(self):
        if not self.file_path.exists():
            return []
        with open(self.file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save_movies(self):
        self.file_path.parent.mkdir(exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.movies, f, indent=2)

    def fetch_movie(self, title: str):
        url = f"http://www.omdbapi.com/?t={title}&apikey={self.api_key}"
        res = requests.get(url, timeout=5)
        data = res.json()

        if data.get("Response") != "True":
            return None

        year_str = data.get("Year", "N/A")
        year = year_str[:4] if year_str[:4].isdigit() else "N/A"

        movie = {
            "title": data.get("Title"),
            "year": year,
            "genre": data.get("Genre"),
            "director": data.get("Director"),
            "rating": data.get("imdbRating"),
            "plot": data.get("Plot")
        }

        self.movies.append(movie)
        self._save_movies()

        return movie
