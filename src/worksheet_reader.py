def sheet_reader(sheet):
    rows = sheet.iter_rows(values_only = True)
    row_list = []
    for row in rows:
        row_list.append(row)
    return row_list