"""Test funzionali delle API (pytest).

I test usano un database separato (TEST_DATABASE_URL nel file .env) che viene
ricreato vuoto prima di ogni test.
"""
import os
from datetime import date, timedelta
from pathlib import Path

from dotenv import dotenv_values

# IMPORTANTE: il database di test va impostato PRIMA di importare qualsiasi modulo "app",
# perche' app.config legge DATABASE_URL nel momento in cui viene importato.
settings = dotenv_values(Path(__file__).resolve().parents[2] / ".env")
test_url = os.environ.get("TEST_DATABASE_URL") or settings.get("TEST_DATABASE_URL")
real_url = os.environ.get("DATABASE_URL") or settings.get("DATABASE_URL")
if not test_url or test_url == real_url:
    raise RuntimeError("Imposta in .env un TEST_DATABASE_URL diverso da DATABASE_URL")
os.environ["DATABASE_URL"] = test_url

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from app.database import Base, SessionLocal, engine  # noqa: E402
from app.main import app  # noqa: E402
from app.models import Category, CulturalItem, Room, Tariff, User  # noqa: E402
from app.security import hash_password  # noqa: E402

client = TestClient(app)
TOMORROW = str(date.today() + timedelta(days=1))


@pytest.fixture(autouse=True)
def database():
    """Database pulito con un amministratore, una sala, una categoria, una scheda e due tariffe."""
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        db.add(User(first_name="Admin", last_name="Test", email="admin@test.it",
                    password_hash=hash_password("password123"), role="admin"))
        room = Room(name="Sala Test", description="Sala di prova")
        category = Category(name="Imbarcazioni")
        db.add_all([room, category])
        db.flush()
        db.add(CulturalItem(title="Rete da posta", inventory_code="T-1", description="Rete da pesca",
                            category_id=category.id, room_id=room.id))
        db.add_all([Tariff(name="Intero", price=4), Tariff(name="Gratuito under 18", price=0)])
        db.commit()


def register(email="mario@test.it"):
    response = client.post("/api/auth/register", json={
        "first_name": "Mario", "last_name": "Rossi", "email": email, "password": "password123"})
    return {"Authorization": "Bearer " + response.json()["token"]}


def login_admin():
    response = client.post("/api/auth/login", json={"email": "admin@test.it", "password": "password123"})
    return {"Authorization": "Bearer " + response.json()["token"]}


def book(headers, full=2, free=0, slot="10:00"):
    return client.post("/api/bookings", headers=headers, json={
        "visit_date": TOMORROW, "time_slot": slot,
        "tickets": [{"tariff_id": 1, "quantity": full}, {"tariff_id": 2, "quantity": free}]})


# ---------- registrazione e login ----------
def test_register_and_login():
    response = client.post("/api/auth/register", json={
        "first_name": "Mario", "last_name": "Rossi", "email": "mario@test.it", "password": "password123"})
    assert response.status_code == 201
    assert response.json()["user"]["role"] == "visitor"
    assert client.post("/api/auth/login", json={"email": "mario@test.it", "password": "password123"}).status_code == 200


def test_password_is_not_saved_in_clear():
    register()
    with SessionLocal() as db:
        user = db.query(User).filter_by(email="mario@test.it").one()
        assert user.password_hash != "password123"
        assert user.password_hash.startswith("$2b$")  # hash bcrypt


def test_wrong_password_and_duplicate_email():
    register()
    assert client.post("/api/auth/login", json={"email": "mario@test.it", "password": "sbagliata"}).status_code == 401
    duplicate = client.post("/api/auth/register", json={
        "first_name": "M", "last_name": "R", "email": "mario@test.it", "password": "password123"})
    assert duplicate.status_code == 409


def test_short_password_is_rejected():
    response = client.post("/api/auth/register", json={
        "first_name": "M", "last_name": "R", "email": "x@test.it", "password": "123"})
    assert response.status_code == 422


# ---------- catalogo ----------
def test_catalog_search_and_filters():
    assert len(client.get("/api/items").json()) == 1
    assert len(client.get("/api/items?search=rete").json()) == 1
    assert len(client.get("/api/items?search=bussola").json()) == 0
    assert client.get("/api/items/1").json()["room"]["name"] == "Sala Test"
    assert client.get("/api/items/99").status_code == 404


# ---------- prenotazioni ----------
def test_booking_requires_login():
    response = client.post("/api/bookings", json={"visit_date": TOMORROW, "time_slot": "10:00", "tickets": []})
    assert response.status_code == 401


def test_booking_total():
    response = book(register(), full=2, free=1)
    assert response.status_code == 201
    assert response.json()["people"] == 3
    assert response.json()["total"] == 8.0  # 2 x 4 euro, il bambino e' gratuito
    assert response.json()["status"] == "in_attesa"


def test_group_discount():
    headers = register()
    assert book(headers, full=10).json()["total"] == 32.0   # 40 euro - 20%
    assert book(headers, full=25, slot="11:00").json()["total"] == 70.0  # 100 euro - 30%


def test_slot_capacity():
    headers = register()
    assert book(headers, full=25).status_code == 201
    response = book(headers, full=6)  # nella fascia restano 5 posti
    assert response.status_code == 409
    free = {s["time_slot"]: s["free"] for s in client.get(f"/api/availability?visit_date={TOMORROW}").json()}
    assert free["10:00"] == 5
    assert free["16:00"] == 30


def test_invalid_date_and_slot():
    headers = register()
    yesterday = str(date.today() - timedelta(days=1))
    response = client.post("/api/bookings", headers=headers, json={
        "visit_date": yesterday, "time_slot": "10:00", "tickets": [{"tariff_id": 1, "quantity": 1}]})
    assert response.status_code == 400
    assert book(headers, slot="14:00").status_code == 400


def test_cancel_own_booking_only():
    mario = register()
    booking_id = book(mario).json()["id"]
    other = register("anna@test.it")
    assert client.post(f"/api/bookings/{booking_id}/cancel", headers=other).status_code == 404
    response = client.post(f"/api/bookings/{booking_id}/cancel", headers=mario)
    assert response.json()["status"] == "annullata"
    assert len(client.get("/api/bookings/mine", headers=mario).json()) == 1


# ---------- feedback ----------
def test_feedback():
    headers = register()
    assert client.post("/api/feedback", headers=headers, json={"rating": 5, "comment": "Bello"}).status_code == 201
    assert client.post("/api/feedback", headers=headers, json={"rating": 7}).status_code == 422


# ---------- area amministrativa ----------
def test_admin_area_is_protected():
    assert client.get("/api/admin/dashboard").status_code == 401
    assert client.get("/api/admin/dashboard", headers=register()).status_code == 403
    assert client.get("/api/admin/dashboard", headers=login_admin()).status_code == 200


def test_admin_confirms_booking_and_dashboard():
    booking_id = book(register(), full=3).json()["id"]
    admin = login_admin()
    response = client.patch(f"/api/admin/bookings/{booking_id}", headers=admin, json={"status": "confermata"})
    assert response.json()["status"] == "confermata"
    data = client.get("/api/admin/dashboard", headers=admin).json()
    assert data["visitors"] == 1
    assert data["confirmed"] == 1
    assert sum(data["people_per_month"]) == 3


def test_admin_catalog_crud():
    admin = login_admin()
    new_item = {"title": "Bussola", "inventory_code": "T-2", "description": "Strumento", "category_id": 1, "room_id": None}
    created = client.post("/api/admin/items", headers=admin, json=new_item)
    assert created.status_code == 201
    item_id = created.json()["id"]
    assert client.post("/api/admin/items", headers=admin, json=new_item).status_code == 409  # codice duplicato
    new_item["title"] = "Bussola nautica"
    assert client.put(f"/api/admin/items/{item_id}", headers=admin, json=new_item).json()["title"] == "Bussola nautica"
    assert client.delete(f"/api/admin/items/{item_id}", headers=admin).status_code == 200
    assert client.get(f"/api/items/{item_id}").status_code == 404


def test_tests_use_the_test_database():
    """I test non devono mai toccare il database reale del sito."""
    assert engine.url.render_as_string(hide_password=False) == test_url


def test_errors_that_used_to_return_500():
    """Casi che prima causavano un errore 500 ("Internal Server Error")."""
    # password con lettere accentate oltre i 72 byte gestiti da bcrypt
    response = client.post("/api/auth/register", json={
        "first_name": "M", "last_name": "R", "email": "lunga@test.it", "password": "è" * 40})
    assert response.status_code == 422
    # account senza password valida (come i visitatori dimostrativi)
    with SessionLocal() as db:
        db.add(User(first_name="Demo", last_name="Demo", email="demo@test.it", password_hash="!"))
        db.commit()
    assert client.post("/api/auth/login", json={"email": "demo@test.it", "password": "x"}).status_code == 401
    # modifica di una scheda con un codice inventario gia' usato da un'altra scheda
    admin = login_admin()
    other = {"title": "Bussola", "inventory_code": "T-2", "description": "d", "category_id": 1, "room_id": None}
    item_id = client.post("/api/admin/items", headers=admin, json=other).json()["id"]
    other["inventory_code"] = "T-1"
    assert client.put(f"/api/admin/items/{item_id}", headers=admin, json=other).status_code == 409
