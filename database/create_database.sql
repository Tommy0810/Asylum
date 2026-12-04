-- ASYLUM DIGITAL - creazione dell'utente e dei database (eseguire una sola volta come utente postgres)
--   psql -U postgres -f database/create_database.sql
-- Sostituire PASSWORD_DATABASE con una password a scelta e riportarla nel file .env
CREATE ROLE asylum LOGIN PASSWORD 'PASSWORD_DATABASE';
CREATE DATABASE asylum_digital OWNER asylum ENCODING 'UTF8';
CREATE DATABASE asylum_test OWNER asylum ENCODING 'UTF8';
