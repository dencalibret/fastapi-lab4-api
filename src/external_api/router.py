from fastapi import APIRouter
from fastapi.responses import HTMLResponse
from src.external_api.service import service
from src.external_api.models import CatFactModel, CatImageModel, CatCombinedModel

router = APIRouter(prefix="/external", tags=["External API"])

@router.get("/fact", response_model=CatFactModel)
def get_cat_fact():
    return service.get_cat_fact()

@router.get("/image", response_model=CatImageModel)
def get_cat_image():
    return service.get_cat_image()

@router.get("/cat", response_model=CatCombinedModel)
def get_cat_info():
    return service.get_cat_info()

@router.get("/cat/html", response_class=HTMLResponse)
def get_cat_html():
    data = service.get_cat_info()
    return f"""
    <html><body>
        <img src="{data.image_url}" style="width:400px;border-radius:12px" />
        <p style="font-size:20px">{data.fact}</p>
    </body></html>
    """