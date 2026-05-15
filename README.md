# Tatoeba Python Library

A Python client for the [Tatoeba API](https://api.tatoeba.org/openapi.json).

## Installation

```bash
uv add tatoeba-py
# or
pip install tatoeba-py
```

## Usage

```python
from tatoeba import TatoebaClient

# Use as a context manager to ensure the client is closed
with TatoebaClient() as client:
    # Get a specific sentence by ID
    sentence = client.get_sentence(1, include=["translations", "audio"])
    print(f"Sentence: {sentence.text}")
    
    # Search for sentences
    for s in client.search_sentences(query="apple", lang="eng", limit=10):
        print(f"Found: {s.text}")
        
    # Get user profile
    user = client.get_user("Tatoeba")
    print(f"User {user.username} has role {user.role}")
```

## Features

- **Pydantic Models**: All responses are parsed into type-safe Pydantic models.
- **Pagination**: The `search_sentences` method returns a generator that handles pagination automatically.
- **Error Handling**: Custom exceptions for common API errors (NotFound, RateLimit, etc.).
- **Sync Client**: Clean synchronous client using `httpx`.

## License

MIT
