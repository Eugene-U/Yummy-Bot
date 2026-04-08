import httpx
from pydantic import BaseModel, model_validator
from typing import Optional, List, Any
class Anime(BaseModel):
    anime_id: int
    title: str
    anime_url: str
    poster: str
    year: int
    min_age: str
    status: str
    type: str
    rating: float

    @model_validator(mode="before")
    @classmethod
    def flatten(cls, data: Any) -> Any:
        if isinstance(data, dict):
            return {
                "anime_id": data["anime_id"],
                "title": data["title"],
                "anime_url": data["anime_url"],
                "poster": data["poster"]["big"],
                "year": data["year"],
                "min_age": data["min_age"]["title"],
                "status": data["anime_status"]["title"],
                "type": data["type"]["alias"],
                "rating": round(data["rating"]["average"], 2),
            }
        return data


class SearchResponse(BaseModel):
    response: List[Anime]



class YummyAnimeClient:
    BASE_URL = "https://site.yummyani.me"
    def __init__(self):
        self._client: Optional[httpx.AsyncClient] = None

    async def __aenter__(self) -> "YummyAnimeClient":
        self._client = httpx.AsyncClient(base_url=self.BASE_URL)
        await self._client.__aenter__()
        return self

    async def __aexit__(self, exc_type, exc, tb):
        if self._client:
            await self._client.__aexit__(exc_type, exc, tb)
            self._client = None
    
    @property
    def client(self) -> httpx.AsyncClient:
        if self._client is None:
            raise RuntimeError("Client is not initialized")
        return self._client

    async def search(self, query: str) -> List[Anime]:
        response = await self.client.get(
            self.BASE_URL + "/api/search",
            params={
                "q": query
            }
        )
        response.raise_for_status()
        return SearchResponse.model_validate(response.json()).response
    
    async def get(self, anime_id: int):
        response = await self.client.get(
            self.BASE_URL + f"/api/anime/{anime_id}/videos"
        )
        response.raise_for_status()
