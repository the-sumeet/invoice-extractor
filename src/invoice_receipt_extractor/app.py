from __future__ import annotations

from pathlib import Path
from typing import Annotated, Any

from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from invoice_receipt_extractor.extractor import extract_invoice
from .extractor import extract_invoice
from .models import InvoiceData

app = FastAPI(title="Invoice & Receipt Extractor")

TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

def _page_context(
    *,
    raw_text: str = "",
    json_text: str = "",
    error_message: str | None = None,
) -> dict[str, Any]:
    return {
        "raw_text": raw_text,
        "json_text": json_text,
        "error_message": error_message,
    }




@app.get("/", response_class=HTMLResponse)
def read_index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(request, "index.html", _page_context())


@app.post("/extract", response_class=HTMLResponse)
def extract(raw_text: Annotated[str, Form()], request: Request) -> HTMLResponse:
    data = extract_invoice(raw_text)
    return templates.TemplateResponse(request, "index.html", _page_context(json_text=data.model_dump_json(indent=2)))





