from fastapi import FastAPI

from .routers import auth, contributions

app = FastAPI(title="contribtrack")

app.include_router(auth.router)
app.include_router(contributions.router)


@app.get("/healthz")
async def healthz() -> dict[str, str]:
    return {"status": "ok"}
