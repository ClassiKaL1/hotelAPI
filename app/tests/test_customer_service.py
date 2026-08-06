from unittest.mock import MagicMock

import pytest
from app.models.customer import Customer
from app.schemas.customer import CustomerCreate
from app.services.exception import NotFoundError, ValidationError
from app.services.customer_service import CustomerService


def test_create_customer_success():
    fake_repository = MagicMock()
    fake_repository.get_by_email.return_value = None
    fake_repository.create.return_value = Customer(
        id=1, first_name="George", last_name="Papadopoulos", email="george@example.com"
    )

    service = CustomerService(fake_repository)
    result = service.create_customer(
        CustomerCreate(first_name="George", last_name="Papadopoulos", email="george@example.com")
    )

    assert result.id == 1
    fake_repository.create.assert_called_once()


def test_create_customer_duplicate_email_raises():
    fake_repository = MagicMock()
    fake_repository.get_by_email.return_value = Customer(
        id=1, first_name="George", last_name="Papadopoulos", email="george@example.com"
    )

    service = CustomerService(fake_repository)

    with pytest.raises(ValidationError):
        service.create_customer(
            CustomerCreate(first_name="Another", last_name="Person", email="george@example.com")
        )

    fake_repository.create.assert_not_called()


def test_get_customer_not_found_raises():
    fake_repository = MagicMock()
    fake_repository.get_by_id.return_value = None

    service = CustomerService(fake_repository)

    with pytest.raises(NotFoundError):
        service.get_customer(999)

