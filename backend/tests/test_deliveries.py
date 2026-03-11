import pytest


@pytest.mark.asyncio
async def test_create_delivery_success(client, auth_headers):
    payload = {
        "sender_name": "Test Sender Co",
        "sender_address": "100 Sender St, City A",
        "receiver_name": "Jane Doe",
        "receiver_address": "200 Receiver Ave, City B",
        "receiver_phone": "+1-555-1234",
        "package_description": "Electronics order - handle with care",
    }
    response = await client.post(
        "/api/v1/deliveries", json=payload, headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "tracking_number" in data["data"]
    assert data["data"]["status"] == "pending"
    assert data["data"]["tracking_number"].startswith("DEL-")


@pytest.mark.asyncio
async def test_create_delivery_missing_sender_name(client, auth_headers):
    payload = {
        "sender_address": "100 Sender St",
        "receiver_name": "Jane Doe",
        "receiver_address": "200 Receiver Ave",
        "receiver_phone": "+1-555-1234",
        "package_description": "Test package",
    }
    response = await client.post(
        "/api/v1/deliveries", json=payload, headers=auth_headers
    )
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_create_delivery_forbidden_for_driver(client, driver_auth_headers):
    payload = {
        "sender_name": "Test Sender",
        "sender_address": "100 Sender St",
        "receiver_name": "Jane Doe",
        "receiver_address": "200 Receiver Ave",
        "receiver_phone": "+1-555-1234",
        "package_description": "Test package",
    }
    response = await client.post(
        "/api/v1/deliveries", json=payload, headers=driver_auth_headers
    )
    assert response.status_code == 403
    data = response.json()
    assert data["success"] is False


@pytest.mark.asyncio
async def test_list_deliveries_success(client, auth_headers):
    response = await client.get("/api/v1/deliveries", headers=auth_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "pagination" in data


@pytest.mark.asyncio
async def test_list_deliveries_with_filter(client, auth_headers):
    response = await client.get(
        "/api/v1/deliveries?status=pending", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True


@pytest.mark.asyncio
async def test_get_delivery_not_found(client, auth_headers):
    response = await client.get(
        "/api/v1/deliveries/000000000000000000000000", headers=auth_headers
    )
    assert response.status_code == 404
    data = response.json()
    assert data["success"] is False
    assert data["error_code"] == "RESOURCE_NOT_FOUND"


@pytest.mark.asyncio
async def test_get_delivery_success(client, auth_headers, sample_delivery):
    delivery_id = str(sample_delivery["_id"])
    response = await client.get(
        f"/api/v1/deliveries/{delivery_id}", headers=auth_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["tracking_number"] == sample_delivery["tracking_number"]


@pytest.mark.asyncio
async def test_stub_driver_update_returns_501(client, auth_headers):
    response = await client.post(
        "/api/v1/deliveries/fakeid/driver-update", headers=auth_headers
    )
    assert response.status_code == 501


@pytest.mark.asyncio
async def test_unauthenticated_request_returns_error(client):
    response = await client.get("/api/v1/deliveries")
    assert response.status_code in [403, 422]
