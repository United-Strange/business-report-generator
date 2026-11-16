def sheet_reader(sheet):
    rows = sheet.iter_rows(values_only = True)
    row_list = []
    for row in rows:
        row_list.append(row)
    headers = row_list[0]
    data_rows = row_list[1:]
    return headers, data_rows