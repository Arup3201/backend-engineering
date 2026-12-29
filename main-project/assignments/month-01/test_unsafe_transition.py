import pytest
from app.errors import ValidationError

from .unsafe_transition import DeliveryStatus, transition


def test_valid_transition():
    result = transition(DeliveryStatus.PENDING, DeliveryStatus.IN_PROGRESS)
    assert result == DeliveryStatus.IN_PROGRESS

@pytest.mark.xfail(strict=True, reason="succeeded to in_progress transition should be invalid")
def test_illegal_transition():
    with pytest.raises(ValidationError):
        transition(DeliveryStatus.SUCCEEDED, DeliveryStatus.IN_PROGRESS)
