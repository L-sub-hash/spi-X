from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from web.scan_logic import process_scan

router = APIRouter()
templates = Jinja2Templates(directory="templates")

@router.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@router.post("/scan", response_class=HTMLResponse)
async def scan(request: Request, input_value: str = Form(...)):
    result = process_scan(input_value)
    return templates.TemplateResponse("results.html", {"request": request, "result": result})
