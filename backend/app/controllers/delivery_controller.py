from motor.motor_asyncio import AsyncIOMotorDatabase
from app.services.delivery_service import DeliveryService
from app.dao.delivery_dao import DeliveryDAO
from app.models.schemas.delivery import DeliveryCreateSchema, DeliveryUpdateSchema, DeliveryListParams
from app.utils.response_utils import success_response, paginated_response
from app.logger import get_logger

logger = get_logger(__name__)


class DeliveryController:
    def __init__(self, db: AsyncIOMotorDatabase):
        dao = DeliveryDAO(db)
        self.service = DeliveryService(dao)

    async def create_delivery(self, data: DeliveryCreateSchema, user: dict) -> dict:
        logger.info(f"Controller: create_delivery | user={user['_id']}")
        delivery = await self.service.create_delivery(data.model_dump(), user)
        return success_response(delivery, "Delivery created successfully")

    async def get_delivery(self, delivery_id: str, user: dict) -> dict:
        logger.info(f"Controller: get_delivery | id={delivery_id} user={user['_id']}")
        delivery = await self.service.get_delivery(delivery_id)
        return success_response(delivery)

    async def list_deliveries(self, params: DeliveryListParams, user: dict) -> dict:
        logger.info(f"Controller: list_deliveries | user={user['_id']} page={params.page}")
        deliveries, total = await self.service.list_deliveries(
            page=params.page,
            limit=params.limit,
            status=params.status,
            assigned_driver=params.assigned_driver,
            date_from=params.date_from,
            date_to=params.date_to,
            search=params.search,
        )
        return paginated_response(deliveries, total, params.page, params.limit)

    async def update_delivery(
        self, delivery_id: str, data: DeliveryUpdateSchema, user: dict
    ) -> dict:
        logger.info(f"Controller: update_delivery | id={delivery_id} user={user['_id']}")
        delivery = await self.service.update_delivery(delivery_id, data.model_dump(), user)
        return success_response(delivery, "Delivery updated successfully")
