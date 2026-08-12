import pandas as pd

from src.analytics.audit_indicators import (
    compliance_rate,
    errors_by_code,
    invoices_with_errors,
    total_audited_value,
    total_invoices,
    value_with_findings,
)
from src.generator.generate_test_data import generate_invoices
from src.parser.xml_parser import (
    extract_products,
    get_xml_files,
    get_xml_root,
)
from src.reports.report_generator import export_audit_report
from src.validators.validator import validate_record

# Gera massa de testes
generate_invoices(100)


# Lê todos os XMLs gerados
xml_files = get_xml_files("data/input")

all_products = []

for xml_file in xml_files:
    root = get_xml_root(xml_file)
    products = extract_products(root, xml_file.name)

    all_products.extend(products)


# Converte para DataFrame
df = pd.DataFrame(all_products)


# Executa as regras de auditoria
audit_findings = []

for record in all_products:
    errors = validate_record(record)

    for error in errors:
        finding = {
            "invoice_number": record["invoice_number"],
            "issuer": record["issuer"],
            "recipient": record["recipient"],
            "product_value": record["product_value"],
        }

        finding.update(error)

        audit_findings.append(finding)


# Converte os achados para DataFrame
df_audit_findings = pd.DataFrame(audit_findings)


# Calcula os indicadores da auditoria
total = total_invoices(df)

with_errors = invoices_with_errors(df_audit_findings)

compliance = compliance_rate(
    df,
    df_audit_findings,
)

errors = errors_by_code(df_audit_findings)

audited_value = total_audited_value(df)

finding_value = value_with_findings(df_audit_findings)


# Exibe o resumo da auditoria
print("\n=== RESUMO DA AUDITORIA FISCAL ===")

print(f"\nNF-es auditadas:           {total}")
print(f"NF-es com inconsistências: {with_errors}")
print(f"Conformidade:              {compliance:.2f}%")

print(f"\nValor total auditado:       R$ {audited_value:,.2f}")
print(f"Valor em NF-es com erro:   R$ {finding_value:,.2f}")

print("\n=== ACHADOS POR CÓDIGO ===")
print(errors.to_string(index=False))


# Gera relatório Excel
export_audit_report(
    df_audit_findings,
    total,
    with_errors,
    compliance,
    audited_value,
    finding_value,
    errors,
)
