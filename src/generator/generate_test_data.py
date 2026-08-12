import random
import xml.etree.ElementTree as ET
from copy import deepcopy
from pathlib import Path

from src.utils.data_loader import load_json

VALID_OPERATION_RATE = 0.80
VALID_ICMS_RATE = 0.80

CST_DISTRIBUTION = [
    "00",
    "00",
    "00",
    "40",
    "40",
    "40",
    "20",
    "20",
    "00",
    "40",
]


def get_cfop(issuer_uf, recipient_uf):

    is_valid = random.random() < VALID_OPERATION_RATE

    if issuer_uf == recipient_uf:
        if is_valid:
            return "5102"

        return "6102"

    if is_valid:
        return "6102"

    return "5102"


def get_icms_value(base, rate):

    expected_value = base * (rate / 100)

    is_valid = random.random() < VALID_ICMS_RATE

    if is_valid:
        return expected_value

    error_factor = random.uniform(0.85, 1.15)

    return expected_value * error_factor


def get_cst(invoice_number):

    index = (invoice_number - 1) % len(CST_DISTRIBUTION)

    return CST_DISTRIBUTION[index]


def generate_invoice(
    invoice_number,
    issuer,
    recipient,
    product,
    cst,
    force_multiple_errors=False,
):

    template = Path("data/template/nfe_modelo.xml")

    root = ET.parse(template).getroot()
    new_root = deepcopy(root)

    inf_nfe = new_root.find("infNFe")

    ide = inf_nfe.find("ide")
    emit = inf_nfe.find("emit")
    ender_emit = emit.find("enderEmit")
    dest = inf_nfe.find("dest")
    ender_dest = dest.find("enderDest")
    det = inf_nfe.find("det")
    prod = det.find("prod")
    imposto = det.find("imposto")
    icms = imposto.find("ICMS")
    total = inf_nfe.find("total")
    icms_tot = total.find("ICMSTot")

    # Identificação da NF-e
    inf_nfe.set("Id", f"NFe{invoice_number:012d}")
    ide.find("nNF").text = str(invoice_number)

    # Emitente
    emit.find("CNPJ").text = issuer["cnpj"]
    emit.find("xNome").text = issuer["name"]
    ender_emit.find("UF").text = issuer["uf"]

    # Destinatário
    dest.find("CNPJ").text = recipient["cnpj"]
    dest.find("xNome").text = recipient["name"]
    ender_dest.find("UF").text = recipient["uf"]

    # CFOP
    cfop = get_cfop(
        issuer["uf"],
        recipient["uf"],
    )

    if force_multiple_errors:
        if issuer["uf"] == recipient["uf"]:
            cfop = "6102"
        else:
            cfop = "5102"

    # Produto
    prod.find("cProd").text = product["code"]
    prod.find("xProd").text = product["name"]
    prod.find("NCM").text = product["ncm"]
    prod.find("CFOP").text = cfop

    if force_multiple_errors:
        prod.find("NCM").text = "123"

    # Cálculos
    quantity = random.randint(1, 10)
    unit_price = product["price"]
    total_value = quantity * unit_price

    icms_rate = 18.0
    icms_base = total_value

    if force_multiple_errors:
        icms_value = icms_base * 0.20

    elif cst == "40":
        icms_value = 0.0

    else:
        icms_value = get_icms_value(
            icms_base,
            icms_rate,
        )

    # Total
    icms_tot.find("vProd").text = f"{total_value:.2f}"
    icms_tot.find("vNF").text = f"{total_value:.2f}"

    # Valores do produto
    prod.find("qCom").text = str(quantity)
    prod.find("vUnCom").text = f"{unit_price:.2f}"
    prod.find("vProd").text = f"{total_value:.2f}"

    # Cálculo do ICMS
    icms.find("CST").text = cst
    icms.find("vBC").text = f"{icms_base:.2f}"
    icms.find("pICMS").text = f"{icms_rate:.2f}"
    icms.find("vICMS").text = f"{icms_value:.2f}"

    output = Path(f"data/input/nfe_{invoice_number:03d}.xml")

    ET.ElementTree(new_root).write(
        output,
        encoding="utf-8",
        xml_declaration=True,
    )


def generate_invoices(quantity):

    issuers = load_json("issuers.json")
    recipients = load_json("recipients.json")
    products = load_json("products.json")

    for invoice_number in range(1, quantity + 1):
        issuer = random.choice(issuers)
        recipient = random.choice(recipients)
        product = random.choice(products)

        force_multiple_errors = invoice_number == 1

        cst = "40" if force_multiple_errors else get_cst(invoice_number)

        generate_invoice(
            invoice_number,
            issuer,
            recipient,
            product,
            cst,
            force_multiple_errors=force_multiple_errors,
        )
