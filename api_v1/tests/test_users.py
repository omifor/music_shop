from tests.conftest import USER_DATA, USER_EMAIL


def test_create_user(client):
    r = client.post("/user", json=USER_DATA)
    assert r.status_code == 200
    data = r.json()
    assert data["email"] == USER_EMAIL
    assert data["username"] == USER_DATA["username"]
    assert "id" in data
    assert "password" not in data


def test_create_user_wallet_is_created(client, db_session):
    client.post("/user", json=USER_DATA)
    from model.wallet import Wallet
    wallet = db_session.query(Wallet).filter(Wallet.user_id == 1).first()
    assert wallet is not None
    assert wallet.balance == 0.0


def test_create_user_duplicate_email(client):
    client.post("/user", json=USER_DATA)
    r = client.post("/user", json=USER_DATA)
    assert r.status_code == 409


def test_get_me(client, auth_headers, created_user):
    r = client.get("/user/me", headers=auth_headers)
    assert r.status_code == 200
    data = r.json()
    assert data["email"] == USER_EMAIL


def test_get_me_invalid_token(client, created_user):
    r = client.get("/user/me", headers={"Authorization": "Bearer wrong@email.com"})
    assert r.status_code == 404


def test_get_me_no_token(client):
    r = client.get("/user/me")
    assert r.status_code in (401, 403)
