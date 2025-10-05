from pydantic import BaseModel, StrictInt
from typing import List

class CategoryModel(BaseModel):
    id: StrictInt
    name: str

class TagsModel(BaseModel):
    id: StrictInt
    name: str

class PetModel(BaseModel):
    id: StrictInt
    category: CategoryModel
    name: str
    photoUrls: List[str]
    tags: List[TagsModel] | None
    status: str | List[str]

