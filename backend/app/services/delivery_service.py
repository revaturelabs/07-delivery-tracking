from datetime import datetime, timezone
from app.dao.delivery_dao import DeliveryDAO
from app.exceptions import (
    ResourceNotFoundException,
    ConflictException,
    ForbiddenException,
    ValidationException,
)
from app.models.domain.delivery import VALID_STATUS_TRANSITIONS
from app.utils.id_generator import generate_tracking_number
from app.utils.date_utils import utc_now
from app.logger import get_logger

logger = get_logger(__name__)


class DeliveryService:
    def __init__(self, dao: DeliveryDAO):
        self.dao = dao

    async def create_delivery(self, data: dict, user: dict) -> dict:
        logger.info(f"Creating delivery | user={user['_id']}")

        # Only admin/dispatcher can create deliveries
        if user.get("role") not in ("admin", "dispatcher"):
            raise ForbiddenException("create deliveries — only admin/dispatcher allowed")

        tracking_number = generate_tracking_number()
        while await self.dao.find_by_tracking_number_exists(tracking_number):
            tracking_number = generate_tracking_number()

        now = utc_now()
        delivery_doc = {
            "tracking_number": tracking_number,
            "sender_name": data["sender_name"],
            "sender_address": data["sender_address"],
            "receiver_name": data["receiver_name"],
            "receiver_address": data["receiver_address"],
            "receiver_phone": data["receiver_phone"],
            "package_description": data["package_description"],
            "assigned_driver": data.get("assigned_driver") or None,
            "estimated_delivery_date": data.get("estimated_delivery_date") or None,
            "status": "pending",
            "created_by": user["_id"],
            "created_by_name": user.get("name", ""),
            "version": 1,
            "created_at": now,
            "updated_at": now,
        }
        result = await self.dao.create(delivery_doc)
        logger.info(f"Delivery created | tracking_number={tracking_number}")
        return self._serialize(result)

    async def get_delivery(self, delivery_id: str) -> dict:
        logger.info(f"Fetching delivery | id={delivery_id}")
        delivery = await self.dao.find_by_id(delivery_id)
        if not delivery:
            logger.warning(f"Delivery not found | id={delivery_id}")
            raise ResourceNotFoundException("Delivery", delivery_id)
        return self._serialize(delivery)

    async def list_deliveries(
        self,
        page: int,
        limit: int,
        status: str | None = None,
        assigned_driver: str | None = None,
        date_from: str | None = None,
        date_to: str | None = None,
        search: str | None = None,
    ) -> tuple[list[dict], int]:
        logger.info(f"Listing deliveries | page={page} limit={limit} status={status}")
        filter_dict: dict = {}
        if status:
            filter_dict["status"] = status
        if assigned_driver:
            filter_dict["assigned_driver"] = assigned_driver
        if date_from or date_to:
            date_filter: dict = {}
            if date_from:
                date_filter["$gte"] = date_from
            if date_to:
                date_filter["$lte"] = date_to
            filter_dict["estimated_delivery_date"] = date_filter
        if search:
            filter_dict["$or"] = [
                {"tracking_number": {"$regex": search, "$options": "i"}},
                {"receiver_name": {"$regex": search, "$options": "i"}},
                {"receiver_phone": {"$regex": search, "$options": "i"}},
                {"sender_name": {"$regex": search, "$options": "i"}},
            ]

        skip = (page - 1) * limit
        deliveries = await self.dao.find_many(filter_dict, skip, limit)
        total = await self.dao.count(filter_dict)
        return [self._serialize(d) for d in deliveries], total

    async def update_delivery(self, delivery_id: str, data: dict, user: dict) -> dict:
        logger.info(f"Updating delivery | id={delivery_id} user={user['_id']}")
        version = data.pop("version")
        existing = await self.dao.find_by_id(delivery_id)
        if not existing:
            logger.warning(f"Delivery not found for update | id={delivery_id}")
            raise ResourceNotFoundException("Delivery", delivery_id)

        if "status" in data and data["status"]:
            current_status = existing["status"]
            new_status = data["status"]
            allowed = VALID_STATUS_TRANSITIONS.get(current_status, [])
            if new_status not in allowed:
                msg = f"Cannot transition from '{current_status}' to '{new_status}'"
                logger.warning(f"Invalid status transition | {msg}")
                raise ValidationException(msg)

        update_data = {k: v for k, v in data.items() if v is not None}
        update_data["updated_at"] = utc_now()

        result = await self.dao.update(delivery_id, version, update_data)
        if not result:
            logger.warning(f"Concurrent edit conflict | id={delivery_id}")
            raise ConflictException(
                "Record was modified by another user. Please refresh and try again."
            )
        logger.info(f"Delivery updated | id={delivery_id}")
        return self._serialize(result)

    @staticmethod
    def _serialize(doc: dict) -> dict:
        doc["_id"] = str(doc["_id"])
        if doc.get("created_at"):
            doc["created_at"] = doc["created_at"].isoformat()
        if doc.get("updated_at"):
            doc["updated_at"] = doc["updated_at"].isoformat()
        return doc
