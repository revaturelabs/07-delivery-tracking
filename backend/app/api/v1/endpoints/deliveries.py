from fastapi import APIRouter, Depends, HTTPException, Query
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import Optional
from app.database import get_db
from app.utils.auth import get_current_user
from app.controllers.delivery_controller import DeliveryController
from app.models.schemas.delivery import DeliveryCreateSchema, DeliveryUpdateSchema, DeliveryListParams

router = APIRouter(prefix="/deliveries", tags=["Deliveries"])


@router.post("")
async def create_delivery(
    body: DeliveryCreateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = DeliveryController(db)
    return await controller.create_delivery(body, current_user)


@router.get("")
async def list_deliveries(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    status: Optional[str] = Query(None),
    assigned_driver: Optional[str] = Query(None),
    date_from: Optional[str] = Query(None),
    date_to: Optional[str] = Query(None),
    search: Optional[str] = Query(None),
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    params = DeliveryListParams(
        page=page,
        limit=limit,
        status=status,
        assigned_driver=assigned_driver,
        date_from=date_from,
        date_to=date_to,
        search=search,
    )
    controller = DeliveryController(db)
    return await controller.list_deliveries(params, current_user)


@router.get("/{delivery_id}")
async def get_delivery(
    delivery_id: str,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = DeliveryController(db)
    return await controller.get_delivery(delivery_id, current_user)


@router.put("/{delivery_id}")
async def update_delivery(
    delivery_id: str,
    body: DeliveryUpdateSchema,
    db: AsyncIOMotorDatabase = Depends(get_db),
    current_user: dict = Depends(get_current_user),
):
    controller = DeliveryController(db)
    return await controller.update_delivery(delivery_id, body, current_user)


# --- UC-03 Stub: Driver Status Update ---
@router.post("/{delivery_id}/driver-update")
async def driver_status_update(delivery_id: str):
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )


# --- UC-04 Stub: Customer Delivery Portal ---
@router.get("/portal/track")
async def customer_delivery_portal():
    raise HTTPException(
        status_code=501,
        detail="Not implemented — reserved for candidate assessment",
    )
