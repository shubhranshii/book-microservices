from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional
import httpx

CATALOG_SERVICE_URL = "http://catalog-service:8000"  # In Docker/K8s network

app = FastAPI(
    title="Search Service",
    description="Service to search books from the catalog-service.",
    version="1.0.0",
)


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}


@app.get("/search")
async def search_books(
    title: Optional[str] = Query(None),
    author: Optional[str] = Query(None),
    year: Optional[int] = Query(None),
    genre: Optional[str] = Query(None),
):
    """
    Filters books by the given query parameters.
    """
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.get(f"{CATALOG_SERVICE_URL}/books")
            resp.raise_for_status()
        except httpx.RequestError as e:
            raise HTTPException(status_code=502, detail=f"Error contacting catalog-service: {e}")
        except httpx.HTTPStatusError as e:
            raise HTTPException(status_code=resp.status_code, detail=str(e))

    books = resp.json()

    def match(book):
        if title and title.lower() not in book["title"].lower():
            return False
        if author and author.lower() not in book["author"].lower():
            return False
        if year and year != book["year"]:
            return False
        if genre and (book.get("genre") is None or genre.lower() not in book["genre"].lower()):
            return False
        return True

    filtered = [b for b in books if match(b)]
    return {"results": filtered, "count": len(filtered)}
