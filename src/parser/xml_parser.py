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
    products = inf_nfe.findall("det")
    invoice_number = inf_nfe.get("Id")
    issuer = inf_nfe.find("emit").find("xNome").text
    recipient = inf_nfe.find("dest").find("xNome").text

    records = []

    for item in products:
        prod = item.find("prod")
        product_code = prod.find("cProd").text
        product_name = prod.find("xProd").text
        cfop = prod.find("CFOP").text
        ncm = prod.find("NCM").text
        quantity = prod.find("qCom").text
        product_value = prod.find("vProd").text

        record = {
            "file": file_name,
            "invoice_number": invoice_number,
            "issuer": issuer,
            "recipient": recipient,
            "product_code": product_code,
            "product_name": product_name,
            "cfop": cfop,
            "ncm": ncm,
            "quantity": quantity,
            "product_value": product_value,
        }

        records.append(record)

    return records
