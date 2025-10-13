from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")

@router.get("/projects", response_class=HTMLResponse)
async def projects(request: Request):
    project_list = [
        {"name": "FastAPI 포트폴리오 사이트", "desc": "FastAPI와 Jinja2로 제작한 개인 이력서 웹사이트"},
        {"name": "Todo 웹앱", "desc": "Flask 기반으로 CRUD 구현 연습"},
        {"name": "데이터 분석 프로젝트", "desc": "Pandas와 Matplotlib을 활용한 시각화"},
    ]
    return templates.TemplateResponse("projects.html", {"request": request, "projects": project_list})