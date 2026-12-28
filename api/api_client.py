import requests

class ApiClient:
    BASE_URL= "https://automationexercise.com/api"
    
    def create_account(self, user):
        # Test-data keys on the left, then API's parameter names on the right
        payload = {
            "name": user["name"],
            "email": user["email"],
            "password": user["password"],
            "title": user["title"],
            "birth_date": user["day"],
            "birth_month": user["month"],
            "birth_year": user["year"],
            "firstname": user["first_name"],
            "lastname": user["last_name"],
            "company": user["company"],
            "address1": user["address"],
            "address2": user["address2"],
            "country": user["country"],
            "zipcode": user["zipcode"],
            "state": user["state"],
            "city": user["city"],
            "mobile_number": user["mobile_number"],
        }
        return requests.post(
            f"{self.BASE_URL}/createAccount", data=payload, timeout=15
        )
        
    
    def delete_account(self,email,password):
        return requests.delete(
            f"{self.BASE_URL}/deleteAccount",
            data= {"email": email, "password": password},
            timeout= 15,
        )