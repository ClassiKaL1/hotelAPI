from app.models.customer import Customer
from app.repositories.customer_repository import CustomerRepository
from app.schemas.customer import CustomerCreate
from app.services.exception import NotFoundError, ValidationError


class CustomerService:
    def __init__(self, repository: CustomerRepository):
        self.repository = repository

    def create_customer(self, data: CustomerCreate) -> Customer:
        if self.repository.get_by_email(data.email) is not None:
            raise ValidationError(f"Email '{data.email}' is already registered")

        customer = Customer(
            first_name=data.first_name,
            last_name=data.last_name,
            email=data.email,
        )
        return self.repository.create(customer)

    def get_customer(self, customer_id: int) -> Customer:
        customer = self.repository.get_by_id(customer_id)
        if customer is None:
            raise NotFoundError(f"Customer with id {customer_id} not found")
        return customer

    def list_customers(self) -> list[Customer]:
        return self.repository.get_all()