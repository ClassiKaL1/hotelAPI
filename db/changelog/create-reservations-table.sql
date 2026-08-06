--liquibase formatted sql

--changeset nick:3-create-reservations-table
CREATE TABLE reservations (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    customer_id BIGINT NOT NULL,
    hotel_id BIGINT NOT NULL,
    check_in DATE NOT NULL,
    check_out DATE NOT NULL,
    total_price DECIMAL(10,2) NOT NULL,
    status ENUM('active','cancelled') NOT NULL DEFAULT 'active',
    CONSTRAINT fk_reservation_customer FOREIGN KEY (customer_id) REFERENCES customers(id),
    CONSTRAINT fk_reservation_hotel FOREIGN KEY (hotel_id) REFERENCES hotels(id),
    CONSTRAINT check_dates CHECK (check_out > check_in),
    CONSTRAINT check_total_price CHECK (total_price >= 0)
);