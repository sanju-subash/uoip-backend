from fastapi import FastAPI
from app.api.v1.health import router as health_router
from app.api.v1.users import router as users_router
from app.db.database import engine, Base
from app.models import user

app = FastAPI(title="UOIP Backend")

Base.metadata.create_all(bind=engine)

app.include_router(health_router, prefix="/api/v1", tags=["Health"])
app.include_router(users_router, prefix="/api/v1", tags=["Users"])
