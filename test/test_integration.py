import pytest
import json
from main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_endpoint_returns_200_and_valid_json(client):
    """ Verify the route responds with HTTP 200 and valid JSON."""
    response = client.get("/producers/awards/intervals")
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, dict)


def test_invalid_endpoint_returns_404(client):
    """ Verify the route responds with HTTP 200 and valid JSON."""
    response = client.get("/producers/awards/invalid")
    assert response.status_code == 404


def test_response_structure_has_min_and_max_keys(client):
    """ Verify the top-level JSON schema contains 'min' and 'max' lists."""
    response = client.get("/producers/awards/intervals")
    data = json.loads(response.data)

    assert "min" in data
    assert "max" in data
    assert isinstance(data["min"], list)
    assert isinstance(data["max"], list)


def test_camel_case_field_aliases_in_items(client):
    """ Verify Pydantic serializes fields using camelCase aliases."""
    response = client.get("/producers/awards/intervals")
    data = json.loads(response.data)

    expected_keys = {"producer", "interval", "previousWin", "followingWin"}

    for item in data["min"] + data["max"]:
        assert expected_keys.issubset(item.keys())
        assert isinstance(item["producer"], str)
        assert isinstance(item["interval"], int)
        assert isinstance(item["previousWin"], int)
        assert isinstance(item["followingWin"], int)


def test_interval_math_consistency(client):
    """ Verify followingWin - previousWin equals the returned interval."""
    response = client.get("/producers/awards/intervals")
    data = json.loads(response.data)

    for item in data["min"] + data["max"]:
        assert item["followingWin"] - item["previousWin"] == item["interval"]
        assert item["interval"] >= 0


def test_min_interval_is_less_than_or_equal_to_max_interval(client):
    """ Verify min intervals are logically <= max intervals."""
    response = client.get("/producers/awards/intervals")
    data = json.loads(response.data)

    if data["min"] and data["max"]:
        min_val = data["min"][0]["interval"]
        max_val = data["max"][0]["interval"]
        assert min_val <= max_val
