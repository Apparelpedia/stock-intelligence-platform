from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.routers import stocks

app = FastAPI(
    title="Stock Intelligence Platform API",
    description="Stock screener and scoring API for a stock analysis dashboard.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin, "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(stocks.router)


@app.get("/")
async def root():
    return {
        "message": "Stock Intelligence Platform API is running.",
        "docs": "/docs",
        "screener": "/stocks/screener",
    }


@app.get("/health")
async def health():
    return {"status": "ok"}
