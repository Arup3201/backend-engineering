import logging

from app.errors import ValidationError
from app.logging_config import configure_logging

configure_logging("DEBUG")
logger = logging.getLogger("app.event")

try:
    raise ValidationError("Invalid event")
except ValidationError as exc:
    logger.warning(
        exc.safe_message,
        extra={"error_code": exc.code}
    )

try:
    raise TypeError("Sensitive account: 123456789")
except Exception:
    logger.exception(
        "Unexpected processing failure",
        extra={"error_code": "UNEXPECTED_ERROR"}
    )