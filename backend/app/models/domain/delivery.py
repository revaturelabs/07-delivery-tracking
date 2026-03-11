DELIVERY_STATUSES = [
    "pending",
    "picked_up",
    "in_transit",
    "out_for_delivery",
    "delivered",
    "failed",
    "cancelled",
]

VALID_STATUS_TRANSITIONS = {
    "pending": ["picked_up", "failed", "cancelled"],
    "picked_up": ["in_transit", "failed", "cancelled"],
    "in_transit": ["out_for_delivery", "failed", "cancelled"],
    "out_for_delivery": ["delivered", "failed", "cancelled"],
    "delivered": [],
    "failed": [],
    "cancelled": [],
}
