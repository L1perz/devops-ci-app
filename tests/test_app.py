"""Модульные тесты HTTP-интерфейса."""
import pytest
from app import create_app
@pytest.fixture()
def http_client():
    """Создаёт изолированный тестовый клиент Flask."""
    app = create_app()
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client
def test_health(http_client):
    """Проверяет код и тело ответа health endpoint."""
    response = http_client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
def test_index(http_client):
    """Проверяет основные сведения о службе."""
    response = http_client.get("/")
    assert response.status_code == 200
    assert response.get_json() == {
        "service": "devops-ci-app",
        "version": "1.1.0-karchevsky",
        "status": "running",
    }
