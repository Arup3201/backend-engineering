import json
import logging
import os
import sys

from app.config import Settings
from app.domain.events import parse_event
from app.errors import AppError
from app.logging_config import configure_logging

logger = logging.getLogger("app.event")

def main(argv=None) -> int:
    if not argv:
        return 2
    
    file_path = argv[1]
    if not file_path.endswith(".json"):
        return 2

    json_text = ""
    with open(file_path, "r") as file:
        json_text = file.read()

    event = json.loads(json_text)
    try:
        event_input = parse_event(event)
        logger.info(f"external_id: {event_input.external_id}")
        logger.info(f"event_type: {event_input.event_type}")
        logger.info(f"payload byte count: {len(event_input.payload_bytes)}")
        return 0
    except AppError as err:
        logger.warning(err.safe_message, extra={"error_code": err.code})
    except Exception:
        logger.exception("Something unexpected happened!", extra={"error_code": "UNEXPECTED_ERROR"})
    return 2

if __name__=="__main__":
    Settings.from_env(os.env)
    configure_logging("INFO")
    if len(sys.argv) < 2:
        print("Missing one argument: python -m scripts.validate_event event.json")
        sys.exit(1)
    
    sys.exit(main(sys.argv))