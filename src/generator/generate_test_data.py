import xml.etree.ElementTree as ET
from copy import deepcopy
from pathlib import Path


def generate_invoice():
    template = Path("data/template/nfe_modelo.xml")
    tree = ET.parse(template)
    root = tree.getroot()
    new_root = deepcopy(root)
    new_tree = ET.ElementTree(new_root)
    output = Path("data/input/nfe_001.xml")

    new_tree.write(output, encoding="utf-8", xml_declaration=True)
