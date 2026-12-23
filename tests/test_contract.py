import logging

import pytest

from fjell_logging import Operation, Outcome, emit


def test_labels(caplog):
    with caplog.at_level(logging.DEBUG, logger="fjell.operations"):
        for op in Operation:
            for result in Outcome:
                emit(op, result)
    assert len(caplog.records) == len(Operation) * len(Outcome)
    for record, (op, result) in zip(
        caplog.records, ((o, r) for o in Operation for r in Outcome), strict=True
    ):
        assert record.getMessage() == f"operation={op.value} outcome={result.value}"
        assert record.name == "fjell.operations"


@pytest.mark.parametrize("args", [("secret", Outcome.FAILED), (Operation.READ, "secret")])
def test_no_raw_text(caplog, args):
    with caplog.at_level(logging.DEBUG), pytest.raises(TypeError):
        emit(*args)
    assert not caplog.records
