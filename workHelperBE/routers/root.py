from fastapi import APIRouter
from fastapi.responses import HTMLResponse

router = APIRouter()


@router.get("/")
def read_root():
    html_content = "<h1>Hello METANIT.COM!</h1>"
    return HTMLResponse(content=html_content)