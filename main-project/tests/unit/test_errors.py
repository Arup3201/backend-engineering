from app.errors import AppError, ConflictError, NotFoundError, ValidationError


def test_ValidationError():
    error = ValidationError("Invalid event ID")

    assert isinstance(error, ValidationError)
    assert isinstance(error, AppError)

    assert error.code == "VALIDATION_ERROR"
    assert error.safe_message == "Invalid event ID"
    assert str(error) == "Invalid event ID"
    assert len(error.args) == 2

def test_ConflictError():
    error = ConflictError("Duplicate event id found")

    assert isinstance(error, ConflictError)
    assert isinstance(error, AppError)

    assert error.code == "CONFLICT_ERROR"
    assert error.safe_message == "Duplicate event id found"
    assert str(error) == "Duplicate event id found"
    assert len(error.args) == 2

def test_NotFoundError():
    error = NotFoundError("Event not found")

    assert isinstance(error, NotFoundError)
    assert isinstance(error, AppError)

    assert error.code == "NOT_FOUND_ERROR"
    assert error.safe_message == "Event not found"
    assert str(error) == "Event not found"
    assert len(error.args) == 2
