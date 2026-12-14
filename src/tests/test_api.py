import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post():
    """Проверяем, что пост по id=1 возвращается с корректными данными."""
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)

    # 1. Проверяем статус-код
    assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}"

    # 2. Проверяем, что сервер отдал JSON
    data = response.json()

    # 3. Проверяем содержимое ответа
    assert data["id"] == 1
    assert "userId" in data
    assert isinstance(data["title"], str) and len(data["title"]) > 0


def test_create_post():
    """Проверяем создание ресурса через POST."""
    payload = {"title": "тест", "body": "содержимое", "userId": 1}

    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)

    assert response.status_code == 201  # 201 Created

    data = response.json()
    assert data["title"] == payload["title"]  # сервер вернул то, что мы отправили
    assert "id" in data                       # сервер присвоил новый id


def test_post_not_found():
    """Проверяем негативный сценарий: несуществующий пост."""
    response = requests.get(f"{BASE_URL}/posts/999999", timeout=10)

    assert response.status_code == 404
