import uuid

from faker import  Faker

fake =Faker()

def generate_user():
    # Return fresh, unique test user data for every call.\
    return{
        "name": fake.first_name(),
        "email": f"qa_{uuid.uuid4().hex[:10]}@example.com",
        "title": "Mr",
        "password": fake.password(length=12),
        "day": "10",
        "month": "May",
        "year": "1995",
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "company": fake.company(),
        "address": fake.street_address(),
        "address2": fake.secondary_address(),
        "country": "India",
        "state": fake.state(),
        "city": fake.city(),
        "zipcode": fake.postcode(),
        "mobile_number": fake.numerify("##########"),

        
    }
     