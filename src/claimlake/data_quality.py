from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class ClaimRecord:
    age: int | None
    bmi: float | None
    bloodpressure: int | None
    no_of_dependents: int | None
    claim_amount: float | None


def validate_claim(record: ClaimRecord) -> list[str]:
    errors: list[str] = []
    if record.age is None or not 0 <= record.age <= 120:
        errors.append("invalid_age")
    if record.bmi is None or not 10 <= record.bmi <= 80:
        errors.append("invalid_bmi")
    if record.bloodpressure is None or not 40 <= record.bloodpressure <= 220:
        errors.append("invalid_bloodpressure")
    if record.no_of_dependents is None or record.no_of_dependents < 0:
        errors.append("invalid_dependents")
    if record.claim_amount is None or record.claim_amount < 0:
        errors.append("invalid_claim_amount")
    return errors


def quality_summary(records: Iterable[ClaimRecord]) -> dict[str, int]:
    summary: dict[str, int] = {}
    for record in records:
        for error in validate_claim(record):
            summary[error] = summary.get(error, 0) + 1
    return summary
