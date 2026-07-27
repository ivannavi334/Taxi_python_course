from fastapi.testclient import TestClient
from unittest.mock import MagicMock
import pytest
from pytest_mock import mocker
from main import app

class TestOrdersWithMockedExternalServices:
    def test_order_creation_and_progress(self, client):
        client = TestClient(app)
        mock_fetch_route = mocker.patch(
            "main.fetch_route",
            return_value=MagicMock(
                routes=[MagicMock(
                    duration=600,
                    distance=1240,
                    geometry=MagicMock(coordinates=[[0, 0], [1, 1]]),
                    legs=[],
                    weight_name="routability",
                    weight=600
                )]
            )
        )
        order_data = {
            "start": {"latitude": 0, "longitude": 0},
            "end": {"latitude": 1, "longitude": 1}
        }

        response = client.post("/orders", json=order_data)

        assert response.status_code == 200
        response_data = response.json()
        assert "order_id" in response_data
        assert response_data["status"] == "started"

        mock_fetch_route.assert_called_once()

    def test_create_order_with_eta_service_failure(self, mocker):
        client = TestClient(app)
        mocker.patch("main.fetch_route", side_effect=Exception("Service unavailable"))

        order_data = {
            "start": {"latitude": 0, "longitude": 0},
            "end": {"latitude": 1, "longitude": 1}
        }

        response = client.post("/orders", json=order_data)
        assert response.status_code == 200
        order_response = response.json()
        assert "order_id" in order_response
        assert order_response["status"] == "started"
        