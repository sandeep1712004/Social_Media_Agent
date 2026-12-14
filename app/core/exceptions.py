from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi import FastAPI

def register_exception_handlers(app: FastAPI):
    @app.exception_handler(Exception)
    async def unexpected_error(request: Request, exc: Exception):
        return JSONResponse(status_code=500, content={"detail": "Internal server error"})
