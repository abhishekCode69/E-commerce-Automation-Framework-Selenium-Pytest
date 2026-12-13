import uuid

from faker import  Faker

fake =Faker()

def generate_user():
    # Return fresh, unique test user data for every call.\
    return{
        "name": fake.first_name(),
        "email": f"qa_{uuid.uuid4().hex[:10]}@example.com",
        
    }
     