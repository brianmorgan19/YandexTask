
class Endpoints:

    upload_image_on_pet = lambda self, pet_id: f"/pet/{pet_id}/uploadImage"
    add_pet = "/pet"
    update_pet = "/pet"
    find_by_status = "/pet/findByStatus"
    get_pet_by_id = lambda self,pet_id: f"/pet/{pet_id}"
    update_pet_with_form_data = lambda self,pet_id: f"/pet/{pet_id}"
    delete_pet = lambda self,pet_id: f"/pet/{pet_id}"
    