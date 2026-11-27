from app.logging_config import JSONFormatter
import json
import logging


def test_json_formatter_info():
    record = logging.LogRecord(
        name="app.test",
        level=logging.INFO, 
        pathname=__file__, 
        lineno=1, 
        msg="Processing event %s", 
        args=("evt_123", ), 
        exc_info=None
    )
    formatter = JSONFormatter()

    result = formatter.format(record)
    data = json.loads(result)

    assert data["logger"] == "app.test"
    assert data["level"] == "INFO"
    assert data["request_id"] is None
    assert data["error_code"] is None
    assert data["message"] == "Processing event evt_123"
    assert isinstance(data["timestamp"], str)

def test_json_formatter_error():
    record = logging.LogRecord(
        name="app.test", 
        level=logging.ERROR, 
        pathname=__file__, 
        lineno=1, 
        msg="Processing event %s", 
        args=("evt_123", ), 
        exc_info=None
    )
    record.request_id = "req_123"
    record.error_code = "VALIDATION_ERROR"
    formatter = JSONFormatter()

    result = formatter.format(record)
    data = json.loads(result)

    assert data["logger"] == "app.test"
    assert data["level"] == "ERROR"
    assert data["request_id"] == "req_123"
    assert data["error_code"] == "VALIDATION_ERROR"
    assert data["message"] == "Processing event evt_123"
    assert isinstance(data["timestamp"], str)

def test_json_formatter_escaping():
    record = logging.LogRecord(
        name="app.test",
        level=logging.INFO, 
        pathname=__file__, 
        lineno=1, 
        msg='Invalid event: "Missing ID"', 
        args=None, 
        exc_info=None
    )
    formatter = JSONFormatter()

    result = formatter.format(record)
    data = json.loads(result)

    assert data["message"] == 'Invalid event: "Missing ID"'
