from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from pymongo import ReturnDocument


class DeliveryDAO:
    def __init__(self, db: AsyncIOMotorDatabase):
        self.collection = db.deliveries

    async def create(self, data: dict) -> dict:
        result = await self.collection.insert_one(data)
        data["_id"] = result.inserted_id
        return data

    async def find_by_id(self, delivery_id: str) -> dict | None:
        return await self.collection.find_one({"_id": ObjectId(delivery_id)})

    async def find_by_tracking_number(self, tracking_number: str) -> dict | None:
        return await self.collection.find_one({"tracking_number": tracking_number})

    async def update(self, delivery_id: str, version: int, data: dict) -> dict | None:
        return await self.collection.find_one_and_update(
            {"_id": ObjectId(delivery_id), "version": version},
            {"$set": data, "$inc": {"version": 1}},
            return_document=ReturnDocument.AFTER,
        )

    async def find_many(self, filter_dict: dict, skip: int, limit: int) -> list[dict]:
        cursor = (
            self.collection.find(filter_dict)
            .sort("created_at", -1)
            .skip(skip)
            .limit(limit)
        )
        return await cursor.to_list(length=limit)

    async def count(self, filter_dict: dict) -> int:
        return await self.collection.count_documents(filter_dict)

    async def find_by_tracking_number_exists(self, tracking_number: str) -> bool:
        doc = await self.collection.find_one(
            {"tracking_number": tracking_number}, {"_id": 1}
        )
        return doc is not None
