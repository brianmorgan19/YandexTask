from base.base_test import BaseTest
from services.pet_service.model.pet_model import PetModel
import pytest

class TestGetPetById(BaseTest):

    def test_find_pet_by_id_ok(self, create_pet):
        response = create_pet

        data = response.json()
        pet_id = data["id"]

        response_find_pet_by_id = self.petService.find_pet_by_id(pet_id)

        PetModel(**response_find_pet_by_id.json())

        assert response_find_pet_by_id.status_code == 200

    @pytest.mark.parametrize(
            "id,expected_result",
            [
                (-1, 404),
                ("1", 404),
                (None, 404)
            ]
    )
    def test_find_pet_by_id_invalid_data(self, id, expected_result):
        
        response_find_pet_by_id = self.petService.find_pet_by_id(id)

        assert response_find_pet_by_id.status_code == expected_result