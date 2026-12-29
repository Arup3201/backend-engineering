from enum import Enum
from typing import Final

from app.errors import ValidationError


class DeliveryStatus(Enum):
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    RETRY_WAIT = "retry_wait"
    SUCCEEDED = "succeeded"
    FAILED = "failed"

TRANSITION_TABLE: Final = frozenset({
    (DeliveryStatus.PENDING, DeliveryStatus.IN_PROGRESS), 
    (DeliveryStatus.IN_PROGRESS, DeliveryStatus.RETRY_WAIT), 
    (DeliveryStatus.RETRY_WAIT, DeliveryStatus.IN_PROGRESS), 
    (DeliveryStatus.IN_PROGRESS, DeliveryStatus.SUCCEEDED), 
    (DeliveryStatus.IN_PROGRESS, DeliveryStatus.FAILED)
})

def transition(current: DeliveryStatus, 
               target: DeliveryStatus, 
               *, 
               replay: bool = False) -> DeliveryStatus:
    if (current, target) in TRANSITION_TABLE:
        return target

    if current == DeliveryStatus.FAILED and target == DeliveryStatus.PENDING and replay:
        return target

    raise ValidationError(f"Invalid transition from {current.value} to {target.value}")
