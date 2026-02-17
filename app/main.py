from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import HTMLResponse, Response
from fastapi.staticfiles import StaticFiles

from app.image_ops import SUPPORTED_OPERATIONS, edit_image_bytes

app = FastAPI(title="Photo Editor AI", version="1.0.0")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/api/edit")
async def edit_photo(
    image: UploadFile = File(...),
    operation: str = Form(...),
    intensity: float = Form(1.0),
) -> Response:
    if operation not in SUPPORTED_OPERATIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported operation '{operation}'. Supported: {sorted(SUPPORTED_OPERATIONS)}",
        )

    try:
        raw = await image.read()
        edited = edit_image_bytes(raw, operation, intensity)
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=400, detail=f"Failed to edit image: {exc}") from exc

    return Response(content=edited, media_type="image/png")
