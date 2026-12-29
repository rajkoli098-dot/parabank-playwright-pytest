import uuid
from dataclasses import dataclass
from faker import Faker

fake = Faker()


@dataclass
class Customer:
    first_name: str
    last_name: str
    street: str
    city: str
    state: str
    zip_code: str
    phone: str
    ssn: str
    username: str
    password: str


def new_customer() -> Customer:
    first_name = fake.first_name()
    last_name = fake.last_name()
    street = fake.street_address()
    city = fake.city()[:20]
    state = fake.state()
    zip_code = fake.zipcode()
    phone = fake.numerify("##########")
    ssn = fake.ssn()
    username = "raj" + uuid.uuid4().hex[:8]
    password = "Test@1234"
    return Customer(
        first_name = first_name,
        last_name = last_name,
        street = street,
        city = city,
        state = state,
        zip_code = zip_code,
        phone = phone,
        ssn = ssn,
        username = username,
        password = password
    )