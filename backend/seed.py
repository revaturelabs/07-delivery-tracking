import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import bcrypt
from datetime import datetime, timezone


MONGO_URI = "mongodb://localhost:27017"
MONGO_DB_NAME = "delivery_tracking_db"

USERS = [
    {
        "name": "Admin User",
        "email": "admin@test.com",
        "password": "Admin@123",
        "role": "admin",
    },
    {
        "name": "Dispatch Manager",
        "email": "dispatcher@test.com",
        "password": "Dispatcher@123",
        "role": "dispatcher",
    },
    {
        "name": "Driver John",
        "email": "driver@test.com",
        "password": "Driver@123",
        "role": "driver",
    },
]


async def seed():
    client = AsyncIOMotorClient(MONGO_URI)
    db = client[MONGO_DB_NAME]

    # Seed users
    user_ids = {}
    for user_data in USERS:
        existing = await db.users.find_one({"email": user_data["email"]})
        if existing:
            print(f"  User '{user_data['email']}' already exists, skipping.")
            user_ids[user_data["role"]] = str(existing["_id"])
            continue
        now = datetime.now(timezone.utc)
        doc = {
            "name": user_data["name"],
            "email": user_data["email"],
            "password": bcrypt.hashpw(user_data["password"].encode("utf-8"), bcrypt.gensalt(rounds=12)).decode("utf-8"),
            "role": user_data["role"],
            "created_at": now,
            "updated_at": now,
        }
        result = await db.users.insert_one(doc)
        user_ids[user_data["role"]] = str(result.inserted_id)
        print(f"  Created user: {user_data['email']} / {user_data['password']}")

    # Seed deliveries
    deliveries = [
        {
            "tracking_number": "DEL-20260301-0001",
            "sender_name": "ABC Electronics",
            "sender_address": "123 Warehouse Rd, Industrial Area, City A",
            "receiver_name": "John Smith",
            "receiver_address": "456 Oak Street, Apt 2B, City B",
            "receiver_phone": "+1-555-0101",
            "package_description": "Laptop computer - fragile, handle with care",
            "assigned_driver": user_ids.get("driver", ""),
            "estimated_delivery_date": "2026-03-05",
            "status": "pending",
            "created_by": user_ids.get("dispatcher", ""),
            "created_by_name": "Dispatch Manager",
            "version": 1,
        },
        {
            "tracking_number": "DEL-20260301-0002",
            "sender_name": "Fashion Hub",
            "sender_address": "789 Commerce Blvd, Suite 100, City A",
            "receiver_name": "Emily Davis",
            "receiver_address": "321 Maple Ave, City C",
            "receiver_phone": "+1-555-0202",
            "package_description": "Clothing order - 3 items",
            "assigned_driver": user_ids.get("driver", ""),
            "estimated_delivery_date": "2026-03-04",
            "status": "in_transit",
            "created_by": user_ids.get("admin", ""),
            "created_by_name": "Admin User",
            "version": 2,
        },
        {
            "tracking_number": "DEL-20260302-0001",
            "sender_name": "Book World",
            "sender_address": "555 Library Lane, City A",
            "receiver_name": "Michael Johnson",
            "receiver_address": "999 Pine St, City D",
            "receiver_phone": "+1-555-0303",
            "package_description": "Book collection - 5 hardcover books",
            "assigned_driver": user_ids.get("driver", ""),
            "estimated_delivery_date": "2026-03-06",
            "status": "delivered",
            "created_by": user_ids.get("dispatcher", ""),
            "created_by_name": "Dispatch Manager",
            "version": 3,
        },
        {
            "tracking_number": "DEL-20260302-0002",
            "sender_name": "Home Essentials",
            "sender_address": "100 Market St, City A",
            "receiver_name": "Sarah Williams",
            "receiver_address": "250 Elm Court, City E",
            "receiver_phone": "+1-555-0404",
            "package_description": "Kitchen appliance set",
            "assigned_driver": None,
            "estimated_delivery_date": "2026-03-07",
            "status": "pending",
            "created_by": user_ids.get("admin", ""),
            "created_by_name": "Admin User",
            "version": 1,
        },
        {
            "tracking_number": "DEL-20260303-0001",
            "sender_name": "Tech Parts Co",
            "sender_address": "400 Innovation Dr, City A",
            "receiver_name": "Robert Brown",
            "receiver_address": "750 Cedar Blvd, City F",
            "receiver_phone": "+1-555-0505",
            "package_description": "Computer components - GPU and RAM modules",
            "assigned_driver": user_ids.get("driver", ""),
            "estimated_delivery_date": "2026-03-03",
            "status": "failed",
            "created_by": user_ids.get("dispatcher", ""),
            "created_by_name": "Dispatch Manager",
            "version": 2,
        },
    ]

    for delivery in deliveries:
        existing = await db.deliveries.find_one(
            {"tracking_number": delivery["tracking_number"]}
        )
        if existing:
            print(f"  Delivery '{delivery['tracking_number']}' already exists, skipping.")
            continue
        now = datetime.now(timezone.utc)
        delivery["created_at"] = now
        delivery["updated_at"] = now
        await db.deliveries.insert_one(delivery)
        print(f"  Created delivery: {delivery['tracking_number']} — {delivery['receiver_name']}")

    print("\n--- Seed Summary ---")
    print(f"Users: {await db.users.count_documents({})}")
    print(f"Deliveries: {await db.deliveries.count_documents({})}")
    print("Seed completed successfully.")

    client.close()


if __name__ == "__main__":
    asyncio.run(seed())
