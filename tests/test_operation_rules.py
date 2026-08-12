from src.rules.operation_rules import (
    validate_cfop_by_state,
    validate_cst_icms,
    validate_icms_calculation,
    validate_ncm,
)


def test_cfop_internal_operation():
    record = {
        "issuer_uf": "SP",
        "recipient_uf": "SP",
        "cfop": "5102",
    }

    assert validate_cfop_by_state(record) is None


def test_cfop_interstate_operation():
    record = {
        "issuer_uf": "SP",
        "recipient_uf": "MG",
        "cfop": "6102",
    }

    assert validate_cfop_by_state(record) is None


def test_cfop_invalid_interstate_operation():
    record = {
        "issuer_uf": "SP",
        "recipient_uf": "MG",
        "cfop": "5102",
    }

    error = validate_cfop_by_state(record)

    assert error["code"] == "OP001"


def test_icms_correct_calculation():
    record = {
        "icms_base": 25000.00,
        "icms_rate": 18.00,
        "icms_value": 4500.00,
    }

    assert validate_icms_calculation(record) is None


def test_icms_incorrect_calculation():
    record = {
        "icms_base": 25000.00,
        "icms_rate": 18.00,
        "icms_value": 4000.00,
    }

    error = validate_icms_calculation(record)

    assert error["code"] == "ICMS001"


def test_valid_ncm():
    record = {
        "ncm": "84713012",
    }

    assert validate_ncm(record) is None


def test_invalid_ncm():
    record = {
        "ncm": "8471301",
    }

    error = validate_ncm(record)

    assert error["code"] == "NCM001"


def test_cst_40_without_icms():
    record = {
        "cst": "40",
        "icms_value": 0.00,
    }

    assert validate_cst_icms(record) is None


def test_cst_40_with_icms():
    record = {
        "cst": "40",
        "icms_value": 4500.00,
    }

    error = validate_cst_icms(record)

    assert error["code"] == "CST001"
