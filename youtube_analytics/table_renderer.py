from collections.abc import Mapping, Sequence

from tabulate import tabulate


def render_table(
    columns: Sequence[str],
    rows: Sequence[Mapping[str, object]],
) -> str:
    """Render report rows as a console table."""
    table_data = [
        [_format_cell(row[column]) for column in columns]
        for row in rows
    ]

    return tabulate(
        table_data,
        headers=columns,
        tablefmt="grid",
    )


def _format_cell(value: object) -> object:
    """Render integer-like floats without a decimal part."""
    if isinstance(value, float) and value.is_integer():
        return int(value)

    return value