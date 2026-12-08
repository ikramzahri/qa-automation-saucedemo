"""TC-API: CRUD tests on the Restful Booker practice API."""
import pytest
import requests

TIMEOUT = 15

BOOKING = {
    "firstname": "Ikram",
    "lastname": "Zahri",
    "totalprice": 150,
    "depositpaid": True,
    "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-14"},
    "additionalneeds": "Breakfast",
}


@pytest.fixture(scope="module")
def token(api_url):
    r = requests.post(f"{api_url}/auth", json={"username": "admin", "password": "password123"}, timeout=TIMEOUT)
    assert r.status_code == 200
    return r.json()["token"]


@pytest.fixture
def booking_id(api_url, token):
    r = requests.post(f"{api_url}/booking", json=BOOKING, timeout=TIMEOUT)
    assert r.status_code == 200
    bid = r.json()["bookingid"]
    yield bid
    requests.delete(f"{api_url}/booking/{bid}", cookies={"token": token}, timeout=TIMEOUT)


@pytest.mark.smoke
def test_create_and_read_booking(api_url, booking_id):
    """TC-API-01: a created booking can be read back unchanged."""
    r = requests.get(f"{api_url}/booking/{booking_id}", timeout=TIMEOUT)
    assert r.status_code == 200
    assert r.json() == BOOKING


def test_update_booking_with_token(api_url, token, booking_id):
    """TC-API-02: an authenticated PUT changes the booking."""
    updated = {**BOOKING, "totalprice": 200}
    r = requests.put(f"{api_url}/booking/{booking_id}", json=updated,
                     cookies={"token": token}, timeout=TIMEOUT)
    assert r.status_code == 200
    assert r.json()["totalprice"] == 200


def test_update_without_token_is_refused(api_url, booking_id):
    """TC-API-03: a PUT without a token is rejected (security check)."""
    r = requests.put(f"{api_url}/booking/{booking_id}", json=BOOKING, timeout=TIMEOUT)
    assert r.status_code == 403


def test_deleted_booking_is_gone(api_url, token):
    """TC-API-04: after DELETE, the booking returns 404."""
    bid = requests.post(f"{api_url}/booking", json=BOOKING, timeout=TIMEOUT).json()["bookingid"]
    r = requests.delete(f"{api_url}/booking/{bid}", cookies={"token": token}, timeout=TIMEOUT)
    assert r.status_code == 201
    assert requests.get(f"{api_url}/booking/{bid}", timeout=TIMEOUT).status_code == 404


def test_wrong_credentials_give_no_token(api_url):
    """TC-API-05"""
    r = requests.post(f"{api_url}/auth", json={"username": "admin", "password": "wrong"}, timeout=TIMEOUT)
    assert "token" not in r.json()
