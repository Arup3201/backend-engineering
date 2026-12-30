import itertools
from typing import Final

import pytest
from app.delivery import DeliveryStatus, transition
from app.errors import ValidationError

EXPECTED_TRANSITIONS: Final = frozenset({
    (DeliveryStatus.PENDING, DeliveryStatus.IN_PROGRESS), 
    (DeliveryStatus.IN_PROGRESS, DeliveryStatus.RETRY_WAIT), 
    (DeliveryStatus.RETRY_WAIT, DeliveryStatus.IN_PROGRESS), 
    (DeliveryStatus.IN_PROGRESS, DeliveryStatus.SUCCEEDED), 
    (DeliveryStatus.IN_PROGRESS, DeliveryStatus.FAILED)
})
REPLAY_VALUES = (True, False)
TEST_CASES = tuple(itertools.product(DeliveryStatus, DeliveryStatus, REPLAY_VALUES))

def is_expected_transition(current: DeliveryStatus, target: DeliveryStatus, replay: bool) -> bool:
    return (current, target) in EXPECTED_TRANSITIONS or ( 
             replay and current == DeliveryStatus.FAILED and target == DeliveryStatus.PENDING
        )

def test_delivery_statuses():
    assert set(DeliveryStatus) == {
            DeliveryStatus.PENDING, 
            DeliveryStatus.IN_PROGRESS, 
            DeliveryStatus.RETRY_WAIT, 
            DeliveryStatus.SUCCEEDED,
            DeliveryStatus.FAILED
        }

@pytest.mark.parametrize(
        "current, target, replay", 
        [(current, target, replay) for current, target, replay in TEST_CASES 
         if is_expected_transition(current, target, replay)]
)
def test_valid_transitions(current, target, replay):
    result = transition(current, target, replay=replay)
    assert result == target

@pytest.mark.parametrize(
    "current, target, replay", 
    [(current, target, replay) for current, target, replay in TEST_CASES 
         if not is_expected_transition(current, target, replay)
    ]
)
def test_invalid_transitions(current, target, replay):
    with pytest.raises(ValidationError) as exc_info:
        transition(current, target, replay=replay)

    assert exc_info.value.code == "VALIDATION_ERROR"
