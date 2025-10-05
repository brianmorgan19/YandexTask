import pytest
from services.pet_service.pet_api import PetService

@pytest.fixture
def pet_clean_up():
    
    ids_to_delete = []

    yield ids_to_delete

@pytest.fixture
def create_pet():
    service = PetService()
    response = service.add_new_pet()
    data = response.json()
    id = data["id"]
    yield response
    service.delete_pet(id)