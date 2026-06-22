from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from . import auth, crud, schemas, db
from .ingestion import router as ingestion_router
from .search import router as search_router
from .rag import router as rag_router
from .orchestrator import router as orchestrator_router
from .analytics import router as analytics_router
from .governance import router as governance_router

app = FastAPI(title="Enterprise Chunking - Auth (Phase 1)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/api/auth/register", response_model=schemas.UserOut)
async def register(user: schemas.UserCreate):
    existing = await crud.get_user_by_email(db.db, user.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    created = await crud.create_user(db.db, user)
    return created


@app.post("/api/auth/login", response_model=schemas.Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = await crud.authenticate_user(db.db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    access_token = auth.create_access_token({"sub": user["email"]})
    refresh_token = auth.create_refresh_token({"sub": user["email"]})
    return {"access_token": access_token, "token_type": "bearer", "refresh_token": refresh_token}


@app.post("/api/auth/refresh", response_model=schemas.Token)
async def refresh(token: schemas.RefreshToken):
    try:
        payload = auth.decode_token(token.refresh_token)
        email = payload.get("sub")
        if not email:
            raise HTTPException(status_code=401, detail="Invalid token")
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
    new_access = auth.create_access_token({"sub": email})
    return {"access_token": new_access, "token_type": "bearer", "refresh_token": token.refresh_token}


app.include_router(ingestion_router, prefix="/api/ingestion")
app.include_router(search_router, prefix="/api/search")
app.include_router(rag_router, prefix="/api/rag")
app.include_router(orchestrator_router, prefix="/api/orchestrator")
app.include_router(analytics_router, prefix="/api/analytics")
app.include_router(governance_router, prefix="/api/governance")
