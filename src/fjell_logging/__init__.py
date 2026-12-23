"""Redacted operation events. Configuration belongs to the host."""

import logging
from enum import StrEnum

_LOGGER = logging.getLogger("fjell.operations")


class Operation(StrEnum):
    CREATE = "create"
    READ = "read"
    REPLACE = "replace"
    REMOVE = "remove"
    COPY = "copy"


class Outcome(StrEnum):
    REQUESTED = "requested"
    SUCCESS = "success"
    NOT_FOUND = "not_found"
    DUPLICATE = "duplicate"
    CONFLICT = "conflict"
    FAILED = "failed"


def emit(operation: Operation, outcome: Outcome) -> None:
    """Publish an event containing only two closed-vocabulary labels."""
    if not isinstance(operation, Operation) or not isinstance(outcome, Outcome):
        raise TypeError("expected Operation and Outcome")
    _LOGGER.debug("operation=%s outcome=%s", operation.value, outcome.value)
