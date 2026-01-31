from fastapi import APIRouter, Query
import requests

router = APIRouter(prefix="/search", tags=["University Search"])

@router.get("/universities")
def search_universities(
    name: str = Query(""),
    country: str = Query("")
):
    url = "http://universities.hipolabs.com/search"  # IMPORTANT: http
    params = {
        "name": name,
        "country": country
    }

    try:
        res = requests.get(url, params=params, timeout=10)
        res.raise_for_status()
        return res.json()[:20]
    except Exception:
        return []
