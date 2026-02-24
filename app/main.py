from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI()

BASE_DIR = Path(__file__).parent
INDEX_FILE = BASE_DIR / "index.html"


@app.get("/", response_class=FileResponse)
def get_index():
    return FileResponse(INDEX_FILE, media_type="text/html")
