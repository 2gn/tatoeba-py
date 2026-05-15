class TatoebaError(Exception):
    """Base exception for Tatoeba library."""
    pass

class APIError(TatoebaError):
    """Raised when the API returns an error."""
    def __init__(self, message: str, status_code: int):
        super().__init__(f"{status_code}: {message}")
        self.status_code = status_code

class NotFoundError(APIError):
    """Raised when a resource is not found."""
    pass

class RateLimitError(APIError):
    """Raised when rate limit is exceeded."""
    pass
