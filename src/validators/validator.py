from src.rules.operation_rules import (
    validate_cfop_by_state,
    validate_cst_icms,
    validate_icms_calculation,
    validate_ncm,
)

RULES = [
    validate_cfop_by_state,
    validate_icms_calculation,
    validate_cst_icms,
    validate_ncm,
]


def validate_record(record):

    errors = []

    for rule in RULES:
        error = rule(record)

        if error:
            errors.append(error)

    return errors
