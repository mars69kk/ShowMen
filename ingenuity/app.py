"""Local mock Workbench. Physical mode deliberately unavailable."""
import base64
import binascii
import os
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field

from .core import Engine, GoalDraft
from .gemini import choose, teach_photo


class Reset(BaseModel):
    scenario: Literal["gold", "silver", "bronze", "no-tool"]
    allow_hook: bool = False


class Photo(BaseModel):
    mime: Literal["image/jpeg", "image/png"]
    data: str = Field(max_length=6_000_000)


def create_app(log_dir: Path | None = None, use_gemini: bool = False) -> FastAPI:
    if os.getenv("INGENUITY_MODE", "mock") != "mock":
        raise RuntimeError("Physical mode unavailable: local validation required")
    app = FastAPI(title="Ingenuity AI", docs_url=None, redoc_url=None)
    engine = Engine(log_dir or Path("run-logs"), choose if use_gemini else None)
    app.state.engine = engine

    @app.middleware("http")
    async def local_only(request: Request, call_next):
        if request.url.hostname not in {"localhost", "127.0.0.1", "testserver"}:
            return JSONResponse({"detail": "Local host only"}, status_code=403)
        origin = request.headers.get("origin")
        if origin and origin not in {"http://localhost:8000", "http://127.0.0.1:8000",
                                     "http://testserver"}:
            return JSONResponse({"detail": "Origin rejected"}, status_code=403)
        if request.method == "POST" and request.headers.get("x-ingenuity") != "local":
            return JSONResponse({"detail": "Local UI header required"}, status_code=403)
        response = await call_next(request)
        response.headers["Cache-Control"] = "no-store"
        return response

    @app.exception_handler(ValueError)
    async def invalid(request: Request, exc: ValueError):
        return JSONResponse({"detail": str(exc)}, status_code=409)

    @app.get("/")
    def index():
        return FileResponse(Path(__file__).with_name("workbench.html"))

    @app.get("/api/state")
    def state():
        return engine.state()

    @app.post("/api/reset")
    def reset(body: Reset):
        engine.reset(body.scenario, body.allow_hook)
        return engine.state()

    @app.post("/api/teach")
    def teach(body: GoalDraft):
        engine.teach(body)
        return engine.state()

    @app.post("/api/photo")
    def photo(body: Photo):
        if not use_gemini:
            raise HTTPException(409, "Enable Gemini locally before uploading approved imagery")
        try:
            data = base64.b64decode(body.data, validate=True)
            if not data or len(data) > 4_000_000:
                raise ValueError("Image size unsupported")
            if not (data.startswith(b"\xff\xd8") if body.mime == "image/jpeg"
                    else data.startswith(b"\x89PNG\r\n\x1a\n")):
                raise ValueError("Image signature mismatch")
            draft, model = teach_photo(data, body.mime)
            engine.teach(draft, "Gemini photo: " + model)
        except (ValueError, binascii.Error, RuntimeError):
            raise HTTPException(422, "Photo not interpretable or model unavailable") from None
        return engine.state()

    def command(name):
        def call():
            getattr(engine, name)()
            return engine.state()
        return call

    for name in ("confirm", "step", "stop", "disturb", "resume"):
        app.add_api_route("/api/" + name, command(name), methods=["POST"], name=name)
    return app


app = create_app(use_gemini=os.getenv("INGENUITY_GEMINI") == "1")
