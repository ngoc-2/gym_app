import pytest
from app import app


@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as c:
        yield c


def test_dashboard_requires_login(client):
    # without login, should redirect to login page
    resp = client.get('/dashboard', follow_redirects=False)
    assert resp.status_code in (302, 307)


def test_login_page(client):
    resp = client.get('/')
    assert resp.status_code == 200
    assert b'Admin Login' in resp.data or b'Login' in resp.data


def test_about_page(client):
    resp = client.get('/about')
    assert resp.status_code == 200
    assert b'About this app' in resp.data


def test_members_page_requires_login(client):
    resp = client.get('/members', follow_redirects=False)
    assert resp.status_code in (302, 307)
