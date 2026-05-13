def test_get_wallet(client, auth_headers, created_user):
    r = client.get("/wallet", headers=auth_headers)
    assert r.status_code == 200
    data = r.json()
    assert data["balance"] == 0.0
    assert data["user_id"] == created_user["id"]


def test_deposit(client, auth_headers, created_user):
    r = client.post("/wallet/deposit", json={"amount": 100.0}, headers=auth_headers)
    assert r.status_code == 200
    assert r.json()["balance"] == 100.0


def test_multiple_deposits(client, auth_headers, created_user):
    client.post("/wallet/deposit", json={"amount": 50.0}, headers=auth_headers)
    r = client.post("/wallet/deposit", json={"amount": 30.0}, headers=auth_headers)
    assert r.json()["balance"] == 80.0


def test_withdraw(client, auth_headers, created_user):
    client.post("/wallet/deposit", json={"amount": 100.0}, headers=auth_headers)
    r = client.post("/wallet/withdraw", json={"amount": 40.0}, headers=auth_headers)
    assert r.status_code == 200
    assert r.json()["balance"] == 60.0


def test_withdraw_insufficient_funds(client, auth_headers, created_user):
    client.post("/wallet/deposit", json={"amount": 10.0}, headers=auth_headers)
    r = client.post("/wallet/withdraw", json={"amount": 50.0}, headers=auth_headers)
    assert r.status_code == 400


def test_withdraw_zero_balance(client, auth_headers, created_user):
    r = client.post("/wallet/withdraw", json={"amount": 1.0}, headers=auth_headers)
    assert r.status_code == 400


def test_deposit_invalid_amount(client, auth_headers, created_user):
    r = client.post("/wallet/deposit", json={"amount": 0}, headers=auth_headers)
    assert r.status_code == 422

    r = client.post("/wallet/deposit", json={"amount": -10}, headers=auth_headers)
    assert r.status_code == 422


def test_wallet_no_auth(client):
    r = client.get("/wallet")
    assert r.status_code in (401, 403)
