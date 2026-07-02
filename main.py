from src.parser.xml_parser import (
    get_xml_files,
    get_xml_root,
    extract_products
)

xml_files = get_xml_files("data/input")
all_products = []

for xml_file in xml_files:
    root = get_xml_root(xml_file)
    products = extract_products(root, xml_file.name)

    all_products.extend(products)

print(all_products)