from pydantic import BaseModel, Field, HttpUrl
from src.external_api.config import cat_config as cfg

class CatFactModel(BaseModel):
    fact: str = Field(
        ...,
        min_length=cfg.min_fact_length,
        max_length=cfg.max_fact_length
    )
    length: int = Field(
        ...,
        ge=cfg.min_length_value,
        le=cfg.max_length_value
    )

class CatImageModel(BaseModel):
    url: HttpUrl = Field(
        ...,
        min_length=cfg.min_url_length,
        max_length=cfg.max_url_length
    )

class CatCombinedModel(BaseModel):
    fact: str = Field(
        ...,
        min_length=cfg.min_fact_length,
        max_length=cfg.max_fact_length
    )
    image_url: HttpUrl = Field(
        ...,
        min_length=cfg.min_url_length,
        max_length=cfg.max_url_length
    )