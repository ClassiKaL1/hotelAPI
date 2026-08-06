--liquibase formatted sql

--changeset nick:1-create-hotels-table
CREATE TABLE hotels (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    city VARCHAR(100) NOT NULL,
    stars INT NOT NULL,
    CONSTRAINT check_stars CHECK (stars >= 1 AND stars <= 5)
);