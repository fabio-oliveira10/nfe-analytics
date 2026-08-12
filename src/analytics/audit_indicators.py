def total_invoices(df):
    return df["invoice_number"].nunique()


def invoices_with_errors(df_audit_findings):
    return df_audit_findings["invoice_number"].nunique()


def compliance_rate(df, df_audit_findings):

    total = total_invoices(df)

    if total == 0:
        return 0.0

    errors = invoices_with_errors(df_audit_findings)

    return ((total - errors) / total) * 100


def errors_by_code(df_audit_findings):
    return (
        df_audit_findings["code"]
        .value_counts()
        .rename_axis("code")
        .reset_index(name="quantity")
    )


def total_audited_value(df):
    return df["product_value"].sum()


def value_with_findings(df_audit_findings):
    invoices_with_findings = df_audit_findings.drop_duplicates(subset="invoice_number")

    return invoices_with_findings["product_value"].sum()
