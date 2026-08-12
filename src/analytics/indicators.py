def ranking_by_column(df, column):
    result = (
        df.groupby(column, as_index=False)["product_value"]
        .sum()
        .sort_values("product_value", ascending=False)
    )

    total_revenue = result["product_value"].sum()

    result["participation"] = (result["product_value"] / total_revenue * 100).round(2)

    return result


def top_issuers_by_revenue(df):
    return ranking_by_column(df, "issuer")


def top_recipients_by_revenue(df):
    return ranking_by_column(df, "recipient")


def top_ncms_by_revenue(df):
    return ranking_by_column(df, "ncm")


def top_cfops_by_revenue(df):
    return ranking_by_column(df, "cfop")
