
REQUIRED_HEADERS = (
    "quantity",
    "product",
    "order_id",
    "unit_price"
)


def validator(headers):
    header_positions = {}

    for index, header in enumerate(headers):
        if isinstance(header, str):
            header = header.strip().lower()
            header_positions[header] = index

    missing_headers = []

    for header in REQUIRED_HEADERS:
        if header not in header_positions:
            missing_headers.append(header)

    if missing_headers:
        raise ValueError(
            f"Missing required headers: {', '.join(missing_headers)}"
        )

    return header_positions


def validate_rows(data_rows, header_positions):
    valid_rows = []
    validation_issues = []
    seen_rows = set()

    for row_number, row in enumerate(data_rows, start=2):
        row_issues = []

        quantity = row[header_positions["quantity"]]
        product = row[header_positions["product"]]
        order_id = row[header_positions["order_id"]]
        unit_price = row[header_positions["unit_price"]]

        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            row_issues.append({
                "field": "quantity",
                "value": quantity,
                "message": "quantity must be a positive integer",
                "row_number": row_number
            })

        if not isinstance(product, str) or not product.strip():
            row_issues.append({
                "field": "product",
                "value": product,
                "message": "Product must be a non-empty string",
                "row_number": row_number
            })

        if isinstance(unit_price, bool) or not isinstance(unit_price, (int, float)) or unit_price < 0:
            row_issues.append({
                "field": "unit_price",
                "value": unit_price,
                "message": "the unit_price must be a non-negative number",
                "row_number": row_number
            })

        if order_id is None or (isinstance(order_id, str) and not order_id.strip()):
            row_issues.append({
                "field": "order_id",
                "value": order_id,
                "message": "the order_id cannot be empty",
                "row_number": row_number
            })

        if row_issues:
            validation_issues.extend(row_issues)
            continue

        row_key = (
            str(order_id).strip(),
            product.strip(),
            quantity,
            unit_price
        )

        if row_key in seen_rows:
            validation_issues.append({
                "field": "duplicate_row",
                "value": row_key,
                "message": "Duplicate row; this row was excluded",
                "row_number": row_number
            })
            continue

        seen_rows.add(row_key)

        valid_rows.append({
            "order_id": order_id,
            "product": product,
            "quantity": quantity,
            "unit_price": unit_price
        })

    return valid_rows, validation_issues
