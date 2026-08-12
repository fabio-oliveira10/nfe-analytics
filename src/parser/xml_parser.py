import xml.etree.ElementTree as ET
from pathlib import Path


def get_xml_files(input_folder):
    input_path = Path(input_folder)
    xml_files = list(input_path.glob("*.xml"))
    return xml_files


def get_xml_root(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()
    return root


def extract_products(root, file_name):
    inf_nfe = root.find("infNFe")

    emit = inf_nfe.find("emit")
    dest = inf_nfe.find("dest")

    issuer = emit.find("xNome").text
    issuer_uf = emit.find("enderEmit").find("UF").text

    recipient = dest.find("xNome").text
    recipient_uf = dest.find("enderDest").find("UF").text

    products = inf_nfe.findall("det")
    invoice_number = inf_nfe.get("Id")

    records = []

    for item in products:
        prod = item.find("prod")
        imposto = item.find("imposto")
        icms = imposto.find("ICMS")
        product_code = prod.find("cProd").text
        product_name = prod.find("xProd").text
        cfop = prod.find("CFOP").text
        ncm = prod.find("NCM").text
        quantity = int(float(prod.find("qCom").text))
        product_value = float(prod.find("vProd").text)
        cst = icms.find("CST").text
        icms_base = float(icms.find("vBC").text)
        icms_rate = float(icms.find("pICMS").text)
        icms_value = float(icms.find("vICMS").text)

        record = {
            "file": file_name,
            "invoice_number": invoice_number,
            "issuer": issuer,
            "issuer_uf": issuer_uf,
            "recipient": recipient,
            "recipient_uf": recipient_uf,
            "product_code": product_code,
            "product_name": product_name,
            "cfop": cfop,
            "ncm": ncm,
            "quantity": quantity,
            "product_value": product_value,
            "cst": cst,
            "icms_base": icms_base,
            "icms_rate": icms_rate,
            "icms_value": icms_value,
        }

        records.append(record)

    return records
