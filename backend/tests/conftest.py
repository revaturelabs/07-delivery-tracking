import pytest
import pytest_asyncio
import bcrypt
from httpx import AsyncClient, ASGITransport
from motor.motor_asyncio import AsyncIOMotorClient
from datetime import datetime, timezone
from app.main import app
from app.database import get_db
from app.utils.auth import create_access_token

TEST_MONGO_URI = "mongodb://localhost:27017"
TEST_DB_NAME = "delivery_tracking_test_db"


def hash_pw(password: str) -> str:
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt(rounds=4)).decode("utf-8")


@pytest_asyncio.fixture
async def test_db():
    client = AsyncIOMotorClient(TEST_MONGO_URI)
    db = client[TEST_DB_NAME]
    yield db
    await db.users.drop()
    await db.deliveries.drop()
    client.close()


@pytest_asyncio.fixture
async def admin_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Admin",
        "email": f"testadmin_{now.timestamp()}@test.com",
        "password": hash_pw("Admin@123"),
        "role": "admin",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def dispatcher_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Dispatcher",
        "email": f"testdispatcher_{now.timestamp()}@test.com",
        "password": hash_pw("Dispatcher@123"),
        "role": "dispatcher",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def driver_user(test_db):
    now = datetime.now(timezone.utc)
    user_doc = {
        "name": "Test Driver",
        "email": f"testdriver_{now.timestamp()}@test.com",
        "password": hash_pw("Driver@123"),
        "role": "driver",
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.users.insert_one(user_doc)
    user_doc["_id"] = result.inserted_id
    return user_doc


@pytest_asyncio.fixture
async def auth_headers(admin_user):
    token = create_access_token(
        {"sub": str(admin_user["_id"]), "role": admin_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def driver_auth_headers(driver_user):
    token = create_access_token(
        {"sub": str(driver_user["_id"]), "role": driver_user["role"]}
    )
    return {"Authorization": f"Bearer {token}"}


@pytest_asyncio.fixture
async def client(test_db):
    async def override_get_db():
        return test_db

    app.dependency_overrides[get_db] = override_get_db
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
    app.dependency_overrides.clear()


@pytest_asyncio.fixture
async def sample_delivery(test_db, admin_user):
    now = datetime.now(timezone.utc)
    delivery = {
        "tracking_number": f"DEL-TEST-{int(now.timestamp())}",
        "sender_name": "Test Sender",
        "sender_address": "123 Test St",
        "receiver_name": "Test Receiver",
        "receiver_address": "456 Test Ave",
        "receiver_phone": "+1-555-0000",
        "package_description": "Test package for unit tests.",
        "assigned_driver": None,
        "estimated_delivery_date": "2026-03-15",
        "status": "pending",
        "created_by": str(admin_user["_id"]),
        "created_by_name": "Test Admin",
        "version": 1,
        "created_at": now,
        "updated_at": now,
    }
    result = await test_db.deliveries.insert_one(delivery)
    delivery["_id"] = result.inserted_id
    return delivery
