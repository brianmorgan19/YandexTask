import pytest
from base.base_test import BaseTest
import time 
class TestUpdateFormData(BaseTest):

    def test_update_pet_form_data_ok(self, create_pet):
        response_create_pet = create_pet
        data =  response_create_pet.json()
        pet_id = data["id"]

        data = {
                "name": "Wolfer",
                "status": "sold"
            }
        
        response_updated_form = self.petService.update_pet_form_data(pet_id, data)
        response_updated_pet = self.petService.find_pet_by_id(pet_id)
        updated_pet = response_updated_pet.json()

        print(updated_pet["name"])
        print(data["name"])
        assert updated_pet["name"] == data["name"]
        assert updated_pet["status"] == data["status"]
        

        assert response_updated_form.status_code == 200

    @pytest.mark.parametrize(
            "data, expected_result",
            [
                (
                    {   
                        "name": 123,
                        "status": "sold"
                    }, 405
                ),
                (
                    {   
                        "name": "Flaky",
                        "status": 123
                    }, 405
                )
            ]
    )
    def test_update_pet_form_data_invalid_data(self, create_pet, data, expected_result):
        response_create_pet = create_pet
        data = response_create_pet.json()
        id = data["id"]
        response = self.petService.update_pet_form_data(id, data=data)
        assert response.status_code == expected_result

    @pytest.mark.parametrize(
            "id, expected_result",
            [
               (-1, 405),
               ("abs", 405),
               ("123", 405) 
            ]
    )
    def test_update_pet_form_data_invalid_pet_id(self, id, expected_result):
        data = {
                "name": "Wolfer",
                "status": "sold"
            }
        response = self.petService.update_pet_form_data(id, data=data)
        assert response.status_code == expected_result