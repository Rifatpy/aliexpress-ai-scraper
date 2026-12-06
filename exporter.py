import pandas as pd
import os
from openpyxl import load_workbook


def export_to_excel(all_row, filepath="scraped_products.xlsx"):
    """Append a single row to Excel, creating the file if it doesn't exist."""
    for row_dict in all_row:
        row = pd.DataFrame([row_dict])

        if not os.path.exists(filepath):
            # Create a new file with headers
            row.to_excel(filepath, index=False)
            return

        # Append without overwriting
        book = load_workbook(filepath)
        with pd.ExcelWriter(filepath, engine='openpyxl', mode='a', if_sheet_exists='overlay') as writer:
            writer._book = book  # ✅ private access, safe fallback
            writer._sheets = {ws.title: ws for ws in book.worksheets}
            sheet = writer.sheets['Sheet1']
            start_row = sheet.max_row
            row.to_excel(writer, index=False, header=False, startrow=start_row)

def export_to_csv(data, filepath):
    df = pd.DataFrame(data)
    df.to_csv(filepath, index=False)
