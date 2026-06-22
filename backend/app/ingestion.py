from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from . import db
from .ingest_schemas import UploadResponse, WebsiteIngest, ConfluenceIngest
from uuid import uuid4

router = APIRouter()


@router.post("/upload", response_model=UploadResponse)
async def upload_file(file: UploadFile = File(...)):
    # placeholder: save file to blob storage or local disk, enqueue processing
    doc_id = str(uuid4())
    # store minimal document record
    await db.db["documents"].insert_one({"_id": doc_id, "title": file.filename, "source_type": "upload", "metadata": {}})
    return {"document_id": doc_id, "status": "uploaded"}


@router.post("/website", response_model=UploadResponse)
async def ingest_website(spec: WebsiteIngest):
    doc_id = str(uuid4())
    await db.db["documents"].insert_one({"_id": doc_id, "title": str(spec.url), "source_type": "website", "metadata": spec.metadata or {}})
    return {"document_id": doc_id, "status": "queued"}


@router.post("/confluence", response_model=UploadResponse)
async def ingest_confluence(spec: ConfluenceIngest):
    doc_id = str(uuid4())
    await db.db["documents"].insert_one({"_id": doc_id, "title": f"confluence:{spec.space}:{spec.page_id}", "source_type": "confluence", "metadata": spec.metadata or {}})
    return {"document_id": doc_id, "status": "queued"}
