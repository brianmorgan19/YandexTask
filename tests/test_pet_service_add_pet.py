from base.base_test import BaseTest
from services.pet_service.model.pet_model import PetModel
import pytest


class TestAddPet(BaseTest):
    
    def test_add_pet_ok(self):
        response = self.petService.add_new_pet()
        data = response.json() 

        PetModel(**data)

        assert data["id"] == self.petService.payloads.add_pet["id"] 
        assert data["category"]["id"] == self.petService.payloads.add_pet["category"]["id"]
        assert data["category"]["name"] == self.petService.payloads.add_pet["category"]["name"]
        assert data["name"] == self.petService.payloads.add_pet["name"]
        assert data["photoUrls"][0] == self.petService.payloads.add_pet["photoUrls"][0] 
        assert data["tags"][0]["id"] == self.petService.payloads.add_pet["tags"][0]["id"]
        assert data["tags"][0]["name"] == self.petService.payloads.add_pet["tags"][0]["name"]
        assert data["status"] == self.petService.payloads.add_pet["status"] 

    def test_add_pet_pending_status(self):

        new_payload = {
          "id": 12345,
          "category": {
            "id": 1,
            "name": "Dogs"
          },
          "name": "Sparky",
          "photoUrls": [
            "http://example.com/sparky.jpg"
          ],
          "tags": [
            {
              "id": 10,
              "name": "Playful"
            }
          ],
          "status": "pending"
        }

        response = self.petService.add_new_pet(new_payload)
        data = response.json() 

        PetModel(**data)

        assert data["id"] == self.petService.payloads.add_pet["id"] 
        assert data["category"]["id"] == self.petService.payloads.add_pet["category"]["id"]
        assert data["category"]["name"] == self.petService.payloads.add_pet["category"]["name"]
        assert data["name"] == self.petService.payloads.add_pet["name"]
        assert data["photoUrls"][0] == self.petService.payloads.add_pet["photoUrls"][0] 
        assert data["tags"][0]["id"] == self.petService.payloads.add_pet["tags"][0]["id"]
        assert data["tags"][0]["name"] == self.petService.payloads.add_pet["tags"][0]["name"]
        assert data["status"] == "pending"

    def test_add_pet_sold_status(self):

        new_payload = {
          "id": 12345,
          "category": {
            "id": 1,
            "name": "Dogs"
          },
          "name": "Sparky",
          "photoUrls": [
            "http://example.com/sparky.jpg"
          ],
          "tags": [
            {
              "id": 10,
              "name": "Playful"
            }
          ],
          "status": "sold"
        }

        response = self.petService.add_new_pet(new_payload)
        data = response.json() 

        PetModel(**data)

        assert data["id"] == self.petService.payloads.add_pet["id"] 
        assert data["category"]["id"] == self.petService.payloads.add_pet["category"]["id"]
        assert data["category"]["name"] == self.petService.payloads.add_pet["category"]["name"]
        assert data["name"] == self.petService.payloads.add_pet["name"]
        assert data["photoUrls"][0] == self.petService.payloads.add_pet["photoUrls"][0] 
        assert data["tags"][0]["id"] == self.petService.payloads.add_pet["tags"][0]["id"]
        assert data["tags"][0]["name"] == self.petService.payloads.add_pet["tags"][0]["name"]
        assert data["status"] == "sold"
    
    @pytest.mark.parametrize(
            "id, category_id, category_name, name, photoUrls, tags_id, tags_name, status, expected_result", 
            {
                (None, 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", 5, "Playful", "available", 200),
                (1, None, "Dogs", "Sparky", "http://example.com/sparky.jpg", 5, "Playful", "available", 200),
                (1, 1, None, "Sparky", "http://example.com/sparky.jpg", 5, "Playful", "available", 200),
                (1, 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", None, "Playful", "available", 200),
                (1, 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", 5, None, "available", 200),
                (1, 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", 5, "Playful", None, 200)
            }
    )
    def test_add_new_pet_with_empty_fields_ok(self, id, category_id, category_name, name, photoUrls, tags_id, tags_name, status, expected_result):
        payload = {
            "id": id,
            "category": {
                "id": category_id,
                "name": category_name
            },
            "name": name,
            "photoUrls": [
                photoUrls
            ],
            "tags": [
                {
                "id": tags_id,
                "name": tags_name
                }
            ],
            "status": status
        }

        response = self.petService.add_new_pet(payload)
        assert response.status_code == expected_result

    @pytest.mark.parametrize(
            "id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result",
            [
                (0, 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", 10, "Playful", "available", 405),
                (-1, 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", 10, "Playful", "available", 405),
                ("Abs", 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", 10, "Playful", "available", 405),
            ]
    )
    def test_add_pet_invalid_id(self, id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result):

        new_payload = {
            "id": id,
          "category": {
            "id": category_id,
            "name": category_name
          },
          "name": name,
          "photoUrls": [
            photo_url
          ],
          "tags": [
            {
              "id": tag_id,
              "name": tag_name
            }
          ],
          "status": status
        }

        response = self.petService.add_new_pet(payload=new_payload)
        assert response.status_code == expected_result


    @pytest.mark.parametrize(
            "id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result",
            [
                (12345, 0, "Dogs", "Sparky", "http://example.com/sparky.jpg", 10, "Playful", "available", 405),
                (12345, -1, "Dogs", "Sparky", "http://example.com/sparky.jpg", 10, "Playful", "available", 405),
                (12345, "Abs", "Dogs", "Sparky", "http://example.com/sparky.jpg", 10, "Playful", "available", 405),
            ]
    )
    def test_add_pet_invalid_category_id(self, id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result):

        new_payload = {
            "id": id,
          "category": {
            "id": category_id,
            "name": category_name
          },
          "name": name,
          "photoUrls": [
            photo_url
          ],
          "tags": [
            {
              "id": tag_id,
              "name": tag_name
            }
          ],
          "status": status
        }

        response = self.petService.add_new_pet(payload=new_payload)
        assert response.status_code == expected_result

    @pytest.mark.parametrize(
            "id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result",
            [
                (12345, 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", 0, "Playful", "available", 405),
                (12345, 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", -1, "Playful", "available", 405),
                (12345, 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", "Abs", "Playful", "available", 405),
            ]
    )
    def test_add_pet_invalid_tag_id(self, id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result):

        new_payload = {
            "id": id,
          "category": {
            "id": category_id,
            "name": category_name
          },
          "name": name,
          "photoUrls": [
            photo_url
          ],
          "tags": [
            {
              "id": tag_id,
              "name": tag_name
            }
          ],
          "status": status
        }

        response = self.petService.add_new_pet(payload=new_payload)
        assert response.status_code == expected_result

    @pytest.mark.parametrize(
            "id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result",
            [
                (12345, 1, 123, "Sparky", "http://example.com/sparky.jpg", 10, "Playful", "available", 405),
                (12345, 1, "Tesla", "Sparky", "http://example.com/sparky.jpg", 100, "Playful", "available", 405)
            ]
    )
    def test_add_pet_invalid_category_name(self, id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result):

        new_payload = {
            "id": id,
          "category": {
            "id": category_id,
            "name": category_name
          },
          "name": name,
          "photoUrls": [
            photo_url
          ],
          "tags": [
            {
              "id": tag_id,
              "name": tag_name
            }
          ],
          "status": status
        }

        response = self.petService.add_new_pet(payload=new_payload)
        assert response.status_code == expected_result

    @pytest.mark.parametrize(
            "id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result",
            [
                (12345, 1, "Dogs", "", "http://example.com/sparky.jpg", 10, "Playful", "available", 405),
                (12345, 1, "Dogs", None, "http://example.com/sparky.jpg", 100, "Playful", "available", 405),
                (12345, 1, "Dogs", 123, "http://example.com/sparky.jpg", 100, "Playful", "available", 405),
                (12345, 1, "Dogs", 123.1, "http://example.com/sparky.jpg", 100, "Playful", "available", 405),
            ]
    )
    def test_add_pet_invalid_name(self, id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result):

        new_payload = {
            "id": id,
          "category": {
            "id": category_id,
            "name": category_name
          },
          "name": name,
          "photoUrls": [
            photo_url
          ],
          "tags": [
            {
              "id": tag_id,
              "name": tag_name
            }
          ],
          "status": status
        }

        response = self.petService.add_new_pet(payload=new_payload)
        assert response.status_code == expected_result

    @pytest.mark.parametrize(
            "id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result",
            [
                (12345, 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", 10, "Playful", 123, 405),
                (12345, 1, "Dogs", "Sparky", "http://example.com/sparky.jpg", 10, "Playful", "no-name-status", 405),
            ]
    )
    def test_add_pet_invalid_status(self, id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result):

        new_payload = {
            "id": id,
          "category": {
            "id": category_id,
            "name": category_name
          },
          "name": name,
          "photoUrls": [
            photo_url
          ],
          "tags": [
            {
              "id": tag_id,
              "name": tag_name
            }
          ],
          "status": status
        }

        response = self.petService.add_new_pet(payload=new_payload)
        assert response.status_code == expected_result

    @pytest.mark.parametrize(
            "id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result",
            [
                (12345, 1, "Dogs", "Sparky", ".jpg", 10, "Playful", 123, 405),
                (12345, 1, "Dogs", "Sparky", "http://example.com/sparky", 10, "Playful", "no-name-status", 405),
            ]
    )
    def test_add_pet_invalid_photoUrl(self, id, category_id, category_name, name, photo_url, tag_id, tag_name, status, expected_result):

        new_payload = {
            "id": id,
          "category": {
            "id": category_id,
            "name": category_name
          },
          "name": name,
          "photoUrls": [
            photo_url
          ],
          "tags": [
            {
              "id": tag_id,
              "name": tag_name
            }
          ],
          "status": status
        }

        response = self.petService.add_new_pet(payload=new_payload)
        assert response.status_code == expected_result

    def test_add_pet_invalid_empty_photoUrl_list(self):

            new_payload = {
                "id": 12345,
                "category": {
                    "id": 1,
                    "name": "Dogs"
                },
                "name": "Sparky",
                "photoUrls": [],
                "tags": [
                    {
                    "id": 10,
                    "name": "Playful"
                    }
                ],
                "status": "available"
            }

            response = self.petService.add_new_pet(payload=new_payload)
            assert response.status_code == 400




        

