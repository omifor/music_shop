import pytest
from model.category import Category


@pytest.fixture
def category(db_session):
    cat = Category(name="Guitar", slug="guitar")
    db_session.add(cat)
    db_session.commit()
    db_session.refresh(cat)
    return cat


def test_get_categories_empty(client):
    r = client.get("/categories/")
    assert r.status_code == 200
    assert r.json() == []


def test_get_categories(client, category):
    r = client.get("/categories/")
    assert r.status_code == 200
    data = r.json()
    assert len(data) == 1
    assert data[0]["name"] == "Guitar"
    assert data[0]["slug"] == "guitar"


def test_get_category_by_id(client, category):
    r = client.get(f"/categories/{category.id}")
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == category.id
    assert data["name"] == "Guitar"


def test_get_category_not_found(client):
    r = client.get("/categories/9999")
    assert r.status_code == 404
