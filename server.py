from mcp.server.fastmcp import FastMCP
from book_agent import BookAgent
from movie_agent import MovieAgent

mcp = FastMCP()

book_agent = BookAgent("data/books.json")
movie_agent = MovieAgent("data/movies.json")


@mcp.tool()
def search_book(query: str) -> dict:
    """
    Search book by title or ISBN
    """
    result = book_agent.fetch_book(query)
    return result or {"error": "Book not found"}


@mcp.tool()
def search_movie(title: str) -> dict:
    """
    Search movie by title
    """
    result = movie_agent.fetch_movie(title)
    return result or {"error": "Movie not found"}



if __name__ == "__main__":
    mcp.run()
