import httpx
from typing import List, Optional, Dict, Any, Generator
from .models import Sentence, SentenceDetail, User, Audio
from .exceptions import APIError, NotFoundError, RateLimitError

class TatoebaClient:
    BASE_URL = "https://api.tatoeba.org"

    def __init__(self, timeout: float = 10.0):
        self.client = httpx.Client(base_url=self.BASE_URL, timeout=timeout)

    def _handle_response(self, response: httpx.Response) -> Dict[str, Any]:
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            raise NotFoundError("Resource not found", 404)
        elif response.status_code == 429:
            raise RateLimitError("Rate limit exceeded", 429)
        else:
            raise APIError(response.text, response.status_code)

    def get_sentence(self, sentence_id: int, include: Optional[List[str]] = None) -> SentenceDetail:
        params = {}
        if include:
            params["include"] = ",".join(include)
        
        response = self.client.get(f"/v1/sentences/{sentence_id}", params=params)
        data = self._handle_response(response)
        return SentenceDetail(**data["data"])

    def search_sentences(
        self,
        query: Optional[str] = None,
        lang: Optional[str] = None,
        trans_lang: Optional[str] = None,
        owner: Optional[str] = None,
        tags: Optional[List[str]] = None,
        sort: str = "relevance",
        limit: int = 10,
        after: Optional[int] = None
    ) -> Generator[Sentence, None, None]:
        params = {
            "q": query,
            "lang": lang,
            "trans:lang": trans_lang,
            "owner": owner,
            "tags": tags,
            "sort": sort,
            "limit": limit,
            "after": after
        }
        # Remove None values
        params = {k: v for k, v in params.items() if v is not None}

        count = 0
        while count < limit or limit == 0:
            response = self.client.get("/v1/sentences", params=params)
            data = self._handle_response(response)
            
            sentences = data.get("data", [])
            if not sentences:
                break

            for s in sentences:
                yield Sentence(**s)
                count += 1
                if limit > 0 and count >= limit:
                    return

            # Pagination handling
            if "paging" in data and "next" in data["paging"]:
                # The API uses 'after' for cursor-based pagination
                last_id = sentences[-1]["id"]
                params["after"] = last_id
            else:
                break

    def get_user(self, username: str) -> User:
        response = self.client.get(f"/unstable/users/{username}")
        data = self._handle_response(response)
        return User(**data["data"])

    def get_audio_file_url(self, audio_id: int) -> str:
        """Returns the direct download URL for an audio file."""
        return f"{self.BASE_URL}/v1/audios/{audio_id}/file"

    def close(self):
        self.client.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
