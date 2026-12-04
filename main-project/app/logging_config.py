from datetime import datetime, timezone
import json
import logging


class JSONFormatter(logging.Formatter):

    def format(self, record: logging.LogRecord) -> str:
        if record.exc_info:
            record_dict = {
                "timestamp": datetime.fromtimestamp(record.created, timezone.utc).isoformat(), 
                "level": record.levelname, 
                "logger": record.name, 
                "request_id": getattr(record, "request_id", None), 
                "error_code": getattr(record, "error_code", None),
                "message": record.getMessage(), 
                "exception_type": (
                    record.exc_info[0].__name__ 
                    if record.exc_info[0]
                    else None
                ), 
                "file": record.pathname, 
                "func": record.funcName, 
                "line": record.lineno
            }
        else:
            record_dict = {
                "timestamp": datetime.fromtimestamp(record.created, timezone.utc).isoformat(), 
                "level": record.levelname, 
                "logger": record.name, 
                "request_id": getattr(record, "request_id", None), 
                "error_code": getattr(record, "error_code", None),
                "message": record.getMessage(), 
            }
        return json.dumps(record_dict)

log_level_mapping = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARNING": logging.WARNING,
    "ERROR": logging.ERROR,
    "CRITICAL": logging.CRITICAL
}

# level should be Settings.log_level after validation 
# in Settings.from_env()
def configure_logging(level: str = "INFO") -> None:
    logger = logging.getLogger("app")
    logger.propagate = False

    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()
    
    stream_handler = logging.StreamHandler()
    formatter = JSONFormatter()
    stream_handler.setFormatter(formatter)
    stream_handler.setLevel(log_level_mapping[level])
    logger.setLevel(log_level_mapping[level])
    
    logger.addHandler(stream_handler)
