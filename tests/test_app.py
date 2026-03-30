from http import HTTPStatus

from fastapi.testclient import TestClient

from fastzero.app import app


def test_read_root_deve_retornar_ok_e_ola_mundo():
    client = TestClient(app)
    response = client.get("/Santa")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {"message": "SANTA CRUZ FUTEBOL CLUBE eh cobra"}
