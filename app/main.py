from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
import pathlib

app = FastAPI()

BASE_DIR = pathlib.Path(__file__).resolve().parent

# 정적 파일 (CSS, 이미지 등)
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")

# 라우터 등록 (홈, 프로젝트, 소개 페이지)
from app.routers import home, projects, about
app.include_router(home.router)
app.include_router(projects.router)
app.include_router(about.router)