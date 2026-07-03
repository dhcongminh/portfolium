from fastapi import FastAPI

from .database import Base, engine
from .routers import auth, portfolios, public

app = FastAPI(
    title="Portfolium API",
    description="Create your professional portfolio in minutes.",
    version="1.0.0",
    docs_url="/api/docs",
    openapi_url="/api/openapi.json",
)


@app.on_event("startup")
def on_startup() -> None:
    Base.metadata.create_all(bind=engine)


@app.get("/api/health")
def health():
    return {"status": "ok"}


app.include_router(auth.router, prefix="/api")
app.include_router(portfolios.router, prefix="/api")
app.include_router(public.router, prefix="/api")
