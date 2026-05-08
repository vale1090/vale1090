from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.scan import router as scan_router
from app.core.config import settings
from app.db.session import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)
app.include_router(auth_router)
app.include_router(scan_router)


@app.get("/health")
def health():
    return {"status": "ok"}
