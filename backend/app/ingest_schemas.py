from pydantic import BaseModel, HttpUrl
from typing import Optional


class UploadResponse(BaseModel):
    document_id: str
    status: str


class WebsiteIngest(BaseModel):
    url: HttpUrl
    metadata: Optional[dict] = None


class ConfluenceIngest(BaseModel):
    space: str
    page_id: Optional[str] = None
    metadata: Optional[dict] = None
