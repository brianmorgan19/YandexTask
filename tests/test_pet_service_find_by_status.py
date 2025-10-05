import pytest
from base.base_test import BaseTest
from services.pet_service.model.pet_model import PetModel

class TestFindByStatus(BaseTest):

    @pytest.mark.parametrize(
        "status, expected_result",
        [
            (["available"], 200),
            (["available", "sold"], 200),
            (["available", "sold", "pending"], 200),
        ]
    )
    def test_find_by_status_with_diff_satus_ok(self, status, expected_result):
        response = self.petService.find_pet_by_status(status=status)

        assert response.status_code == expected_result

    @pytest.mark.parametrize(
            "status, expected_result",
            [
                ("", 400),
                (None, 400),
                (123, 400)
            ]
    )
    def test_find_by_status_with_invalid_data(self, status, expected_result):
        params = {
            "status ": status 
        }
        response = self.petService.find_pet_by_status(status=params)
        assert response.status_code == expected_result

        
        