from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class Transcription(BaseModel):
    id: int
    sentence_id: int
    script: str
    text: str
    user_id: Optional[int] = None
    needs_review: bool
    modified: datetime

class Audio(BaseModel):
    id: int
    author: str
    license: str
    download_url: Optional[str] = None
    external_url: Optional[str] = None

class UserLanguage(BaseModel):
    language_code: str
    level: int
    details: Optional[str] = None

class User(BaseModel):
    username: str
    role: Optional[str] = None
    since: Optional[datetime] = None
    languages: List[UserLanguage] = []

class Sentence(BaseModel):
    id: int
    text: str
    lang: str
    script: Optional[str] = None
    owner: Optional[str] = None
    audio: List[Audio] = []
    transcriptions: List[Transcription] = []
    created: Optional[datetime] = None
    modified: Optional[datetime] = None

class Translation(Sentence):
    is_direct: bool = False

class SentenceDetail(Sentence):
    translations: List[List[Translation]] = []
