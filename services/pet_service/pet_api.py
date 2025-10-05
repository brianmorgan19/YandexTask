from base.links import Links
from base.headers import Header
from services.pet_service.endpoints import Endpoints
from services.pet_service.payloads import Paylaods
import requests

class PetService:

    def __init__(self):
        self.links = Links()
        self.headers = Header()
        self.endpoints = Endpoints()
        self.payloads = Paylaods()

    def upload_image(self, pet_id):
        file_path = "files_to_load/image.webp"
        files = {
            "file": open(file_path, "rb")
        }
        data = {
            "additionalMetadata": "meta_data"
        }
        return requests.post(f"{self.links.BASE_URL}{self.endpoints.upload_image_on_pet(pet_id)}", files=files, data=data)

    def add_new_pet(self, payload = None):
        if payload == None:
            payload = self.payloads.add_pet

        return requests.post(f"{self.links.BASE_URL}{self.endpoints.add_pet}", json = payload)
    
    def update_exisiting_pet(self, payload = None):
        if payload == None:
            payload = self.payloads.add_pet

        return requests.put(f"{self.links.BASE_URL}{self.endpoints.update_pet}", json = payload)
    
    def find_pet_by_status(self, status):
        params = {
            "status": status
        }
        return requests.get(f"{self.links.BASE_URL}{self.endpoints.find_by_status}", params=params)
    
    def find_pet_by_id(self, id):
        return requests.get(f"{self.links.BASE_URL}{self.endpoints.get_pet_by_id(id)}")
    
    def update_pet_form_data(self, id, data):
        return requests.post(f"{self.links.BASE_URL}{self.endpoints.update_pet_with_form_data(id)}", data=data)
    
    def delete_pet(self, id):
        return requests.delete(f"{self.links.BASE_URL}{self.endpoints.delete_pet(id)}")