from src.validators.validator import validate_record


def test_validator_returns_multiple_errors():

    record = {
        "issuer_uf": "SP",
        "recipient_uf": "MG",
        "cfop": "5102",
        "ncm": "123",
        "cst": "40",
        "icms_base": 25000.00,
        "icms_rate": 18.00,
        "icms_value": 4500.00,
    }

    errors = validate_record(record)

    codes = {error["code"] for error in errors}

    assert "OP001" in codes
    assert "NCM001" in codes
    assert "CST001" in codes
