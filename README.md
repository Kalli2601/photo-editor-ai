# Photo Editor AI

A lightweight AI-assisted photo editor web app built with FastAPI, Pillow, and a simple browser UI.

## Features

- Upload a photo from your browser
- Apply common enhancement operations:
  - Grayscale
  - Blur
  - Brightness
  - Contrast
  - Sharpen
- Download the edited result
- Health endpoint for monitoring

## Tech Stack

- **Backend:** FastAPI
- **Image processing:** Pillow
- **Frontend:** Vanilla HTML/CSS/JS
- **Testing:** pytest

## Project Structure

- `app/main.py` – FastAPI app and API routes
- `app/image_ops.py` – image processing functions
- `app/schemas.py` – request model definitions
- `static/index.html` – frontend UI
- `tests/test_image_ops.py` – unit tests

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`.

## Run tests

```bash
pytest
```
