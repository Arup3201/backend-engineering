from app.delivery import DeliveryStatus


def transition(current: DeliveryStatus, 
               target: DeliveryStatus, 
               *, 
               replay: bool = False) -> DeliveryStatus:

    return target
