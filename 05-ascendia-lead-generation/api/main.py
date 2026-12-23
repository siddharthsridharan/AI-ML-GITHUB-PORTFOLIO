"""FastAPI application. Run with: uvicorn api.main:app --reload"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from api.routes import export, health, leads, review

app = FastAPI(title="B2B Lead Research Pipeline API", version="0.1.0")


@app.exception_handler(NotImplementedError)
async def not_implemented(_: Request, exc: NotImplementedError) -> JSONResponse:
    """Report unbuilt features as HTTP 501 instead of a generic server error."""
    return JSONResponse(status_code=501, content={"detail": str(exc) or "Not implemented"})


for module in (health, leads, review, export):
    app.include_router(module.router, prefix="/api")
