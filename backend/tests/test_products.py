import pytest
from model.category import Category
from model.product import Product


@pytest.fixture
def category(db_session):
    cat = Category(name="Guitar", slug="guitar")
    db_session.add(cat)
    db_session.commit()
    db_session.refresh(cat)
    return cat


@pytest.fixture
def product(db_session, category):
    p = Product(name="Fender Stratocaster", price=999.99, category_id=category.id)
    db_session.add(p)
    db_session.commit()
    db_session.refresh(p)
    return p


def test_get_products_empty(client):
    r = client.get("/products/")
    assert r.status_code == 200
    data = r.json()
    assert data["products"] == []
    assert data["total"] == 0


def test_get_products(client, product):
    r = client.get("/products/")
    assert r.status_code == 200
    data = r.json()
    assert data["total"] == 1
    assert data["products"][0]["name"] == "Fender Stratocaster"
    assert data["products"][0]["price"] == 999.99


def test_get_product_by_id(client, product):
    r = client.get(f"/products/{product.id}")
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == product.id
    assert data["category"]["slug"] == "guitar"


def test_get_product_not_found(client):
    r = client.get("/products/9999")
    assert r.status_code == 404


def test_get_products_by_category(client, product, category):
    r = client.get(f"/products/category/{category.id}")
    assert r.status_code == 200
    data = r.json()
    assert data["total"] == 1
    assert data["products"][0]["category_id"] == category.id


def test_get_products_by_category_not_found(client):
    r = client.get("/products/category/9999")
    assert r.status_code == 404
