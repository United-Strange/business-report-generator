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