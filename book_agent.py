import json
from pathlib import Path
import requests


class BookAgent:
    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.books = self._load_books()

    def _load_books(self):
        if not self.file_path.exists():
            return []
        with open(self.file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save_books(self):
        self.file_path.parent.mkdir(exist_ok=True)
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.books, f, indent=2, ensure_ascii=False)

    def _is_isbn(self, query: str) -> bool:
        q = query.replace("-", "").strip()
        return q.isdigit() and len(q) in (10, 13)

    def fetch_book(self, query: str):
        clean = query.replace("-", "").strip()

        if self._is_isbn(query):
            url = f"https://www.googleapis.com/books/v1/volumes?q=isbn:{clean}"
        else:
            url = f"https://www.googleapis.com/books/v1/volumes?q=intitle:{query}"

        res = requests.get(url, timeout=5)
        if res.status_code != 200:
            return None

        data = res.json()
        if "items" not in data:
            return None

        info = data["items"][0]["volumeInfo"]

        isbn = None
        for i in info.get("industryIdentifiers", []):
            if i["type"] in ("ISBN_10", "ISBN_13"):
                isbn = i["identifier"]
                break

        book = {
            "title": info.get("title", "Unknown"),
            "author": ", ".join(info.get("authors", ["Unknown"])),
            "year": info.get("publishedDate", "N/A")[:4],
            "isbn": isbn,
            "description": info.get("description", "No description available")
        }

        self.books.append(book)
        self._save_books()

        return book
