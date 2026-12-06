import json
import logging
import os
import sys

from app.config import Settings
from app.domain.events import parse_event
from app.errors import AppError, ConfigurationError, ValidationError
from app.logging_config import configure_logging

logger = logging.getLogger("app.event")

def main(args=None) -> int:

    try:
        settings = Settings.from_env(os.environ)
    except ConfigurationError as err:
        print("Configuration failure: "+err.safe_message, file=sys.stderr)
        return 3

    configure_logging(settings.log_level)

    if not args or len(args) < 2:
        logger.error("Format: validate_event.py event.json", extra={"error_code": "INPUT_ERROR"})
        return 2

    file_path = args[1]
    if not file_path.endswith(".json"):
        logger.error("Event file needs to be JSON", extra={"error_code": "INPUT_ERROR"})
        return 2

    try:
        with open(file_path, "r", encoding="UTF-8") as file:
            json_text = file.read()
    except (OSError, UnicodeError):
        logger.error("Unable to read the input event file", extra={"error_code": "INPUT_ERROR"})
        return 2
    except Exception:
        logger.exception("Something unexpected happened!", extra={"error_code": "UNEXPECTED_ERROR"})
        return 1

    try:
        try:
            event = json.loads(json_text)
        except json.JSONDecodeError as err:
            raise ValidationError("Event input is an invalid JSON") from err
        
        event_input = parse_event(event)
        logger.info(
            "Parsed event successfully. external_id=%s event_type=%s", 
            event_input.external_id, event_input.event_type
        )
        return 0
    except AppError as err:
        logger.warning(err.safe_message, extra={"error_code": err.code})
        return 2
    except Exception:
        logger.exception("Something unexpected happened!", extra={"error_code": "UNEXPECTED_ERROR"})
        return 1

if __name__=="__main__":    
    sys.exit(main(sys.argv))