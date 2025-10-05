from base.base_test import BaseTest
import pytest

class TestDeletePet(BaseTest):

    def test_delete_pet_ok(self, create_pet):
        response = create_pet
        data = response.json()
        id = data["id"]

        response_delete_pet = self.petService.delete_pet(id)
        response_delete_pet.status_code == 200

    @pytest.mark.parametrize(
            "id, expected_result",
            [
                (-1, 400),
                ("1", 400),
                ("abs", 400),
                (None, 400)
            ]
    )
    def test_delete_pet_invalid_id(self, id, expected_result, create_pet):

        response_delete_pet = self.petService.delete_pet(id)
        assert response_delete_pet.status_code == expected_result
