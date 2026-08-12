def validate_cfop_by_state(record):

    issuer_uf = record["issuer_uf"]
    recipient_uf = record["recipient_uf"]
    cfop = record["cfop"]

    if issuer_uf == recipient_uf:
        if cfop.startswith("5"):
            return None

        return {
            "code": "OP001",
            "severity": "CRÍTICO",
            "message": ("Operação interna deve utilizar CFOP iniciado por 5."),
            "issuer_uf": issuer_uf,
            "recipient_uf": recipient_uf,
            "cfop": cfop,
            "expected": "CFOP iniciado por 5",
        }

    if cfop.startswith("6"):
        return None

    return {
        "code": "OP001",
        "severity": "CRÍTICO",
        "message": ("Operação interestadual deve utilizar CFOP iniciado por 6."),
        "issuer_uf": issuer_uf,
        "recipient_uf": recipient_uf,
        "cfop": cfop,
        "expected": "CFOP iniciado por 6",
    }


def validate_icms_calculation(record):

    expected_value = round(
        record["icms_base"] * (record["icms_rate"] / 100),
        2,
    )

    informed_value = round(
        record["icms_value"],
        2,
    )

    if abs(expected_value - informed_value) <= 0.01:
        return None

    return {
        "code": "ICMS001",
        "severity": "CRÍTICO",
        "message": "Valor do ICMS divergente do cálculo esperado.",
        "expected": expected_value,
        "informed": informed_value,
        "difference": round(
            abs(informed_value - expected_value),
            2,
        ),
    }


def validate_cst_icms(record):

    cst = record["cst"]
    icms_value = record["icms_value"]

    if cst == "40" and icms_value > 0:
        return {
            "code": "CST001",
            "severity": "CRÍTICO",
            "message": "CST 40 informado com ICMS destacado.",
            "cst": cst,
            "icms_value": icms_value,
            "expected": "ICMS igual a zero",
        }

    return None


def validate_ncm(record):

    ncm = record["ncm"]

    if not ncm or len(ncm) != 8 or not ncm.isdigit():
        return {
            "code": "NCM001",
            "severity": "CRÍTICO",
            "message": "NCM inválido ou com formato incorreto.",
            "ncm": ncm,
            "expected": "NCM com 8 dígitos numéricos",
        }

    return None