import pandas as pd
from openpyxl.styles import Font
from openpyxl.utils import get_column_letter


def export_audit_report(
    df_audit_findings,
    total,
    with_errors,
    compliance,
    audited_value,
    finding_value,
    errors,
):
    summary = pd.DataFrame(
        {
            "Indicador": [
                "NF-es auditadas",
                "NF-es com inconsistências",
                "Conformidade",
                "Valor total auditado",
                "Valor em NF-es com erro",
            ],
            "Valor": [
                total,
                with_errors,
                compliance,
                audited_value,
                finding_value,
            ],
        }
    )

    output_path = "data/output/auditoria_fiscal.xlsx"

    with pd.ExcelWriter(
        output_path,
        engine="openpyxl",
    ) as writer:
        summary.to_excel(
            writer,
            sheet_name="Resumo",
            index=False,
        )

        errors.to_excel(
            writer,
            sheet_name="Achados por código",
            index=False,
        )

        df_audit_findings.to_excel(
            writer,
            sheet_name="Detalhamento",
            index=False,
        )

        workbook = writer.book

        # Formatação geral das planilhas
        for worksheet in workbook.worksheets:
            # Cabeçalho em negrito
            for cell in worksheet[1]:
                cell.font = Font(bold=True)

            # Congela o cabeçalho
            worksheet.freeze_panes = "A2"

            # Ajusta a largura das colunas
            for column_cells in worksheet.columns:
                max_length = 0

                column_letter = get_column_letter(column_cells[0].column)

                for cell in column_cells:
                    if cell.value is not None:
                        cell_length = len(str(cell.value))
                        max_length = max(
                            max_length,
                            cell_length,
                        )

                worksheet.column_dimensions[column_letter].width = min(
                    max_length + 2, 50
                )

        # Formatação da aba Resumo
        resumo = workbook["Resumo"]

        resumo.column_dimensions["B"].width = 25

        # Conformidade
        resumo["B4"] = compliance / 100
        resumo["B4"].number_format = "0.00%"

        # Valores monetários
        resumo["B5"].number_format = "R$ #,##0.00"
        resumo["B6"].number_format = "R$ #,##0.00"

        # Formatação dos valores monetários
        # na aba de detalhamento
        detalhamento = workbook["Detalhamento"]

        for cell in detalhamento["D"][1:]:
            if cell.value is not None:
                cell.number_format = "R$ #,##0.00"

        # Formatação dos valores monetários
        # adicionais dos achados
        for column in detalhamento.iter_cols():
            header = column[0].value

            if header in {
                "expected",
                "informed",
                "difference",
            }:
                for cell in column[1:]:
                    if cell.value is not None:
                        cell.number_format = "R$ #,##0.00"
