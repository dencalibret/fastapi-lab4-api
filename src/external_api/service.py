import requests
from src.external_api.models import CatFactModel, CatImageModel, CatCombinedModel

class CatService:
    fact_url = "https://catfact.ninja/fact"
    image_url = "https://api.thecatapi.com/v1/images/search"

    def get_cat_fact(self) -> CatFactModel:
        r = requests.get(self.fact_url, timeout=10)
        r.raise_for_status()
        return CatFactModel(**r.json())

    def get_cat_image(self) -> CatImageModel:
        r = requests.get(self.image_url, timeout=10)
        r.raise_for_status()
        data = r.json()
        return CatImageModel(url=data[0]["url"])

    def get_cat_info(self) -> CatCombinedModel:
        fact = self.get_cat_fact()
        image = self.get_cat_image()
        return CatCombinedModel(fact=fact.fact, image_url=image.url)

service = CatService()