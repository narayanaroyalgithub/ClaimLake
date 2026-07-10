from claimlake.data_quality import ClaimRecord, quality_summary, validate_claim


def test_valid_claim_has_no_errors():
    record = ClaimRecord(60, 24.3, 72, 1, 13112.6)
    assert validate_claim(record) == []


def test_invalid_claim_reports_multiple_errors():
    record = ClaimRecord(None, 4.0, 500, -1, -10.0)
    assert validate_claim(record) == [
        "invalid_age",
        "invalid_bmi",
        "invalid_bloodpressure",
        "invalid_dependents",
        "invalid_claim_amount",
    ]


def test_quality_summary_counts_errors():
    records = [
        ClaimRecord(None, 22.0, 80, 0, 10.0),
        ClaimRecord(40, 31.5, 130, 2, -5.0),
    ]
    assert quality_summary(records) == {"invalid_age": 1, "invalid_claim_amount": 1}
