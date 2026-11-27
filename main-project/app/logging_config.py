from datetime import datetime, timezone
import json
import logging


class JSONFormatter(logging.Formatter):

    def format(self, record: logging.LogRecord) -> str:
        record_dict = {
            "timestamp": datetime.fromtimestamp(record.created, timezone.utc).isoformat(), 
            "level": record.levelname, 
            "logger": record.name, 
            "request_id": getattr(record, "request_id", None), 
            "error_code": getattr(record, "error_code", None),
            "message": record.getMessage()
        }
        return json.dumps(record_dict)
