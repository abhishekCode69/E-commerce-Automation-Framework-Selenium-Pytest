import requests

class ApiClient:
    BASE_URL= "https://automationexercise.com/api"
    
    def delete_account(self,email,password):
        return requests.delete(
            f"{self.BASE_URL}/deleteAccount",
            data= {"email": email, "password": password},
            timeout= 15,
        )