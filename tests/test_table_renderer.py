from youtube_analytics.table_renderer import render_table


def test_render_table_renders_headers_and_rows():
    columns = ("title", "ctr", "retention_rate")
    rows = [
        {
            "title": "Video 1",
            "ctr": 25.0,
            "retention_rate": 22.0,
        },
        {
            "title": "Video 2",
            "ctr": 18.5,
            "retention_rate": 35.0,
        },
    ]

    table = render_table(columns, rows)

    assert "title" in table
    assert "ctr" in table
    assert "retention_rate" in table
    assert "Video 1" in table
    assert "Video 2" in table
    assert "25" in table
    assert "18.5" in table


def test_render_table_formats_integer_floats_without_decimal_part():
    columns = ("ctr",)
    rows = [{"ctr": 25.0}]

    table = render_table(columns, rows)

    assert "25.0" not in table
    assert "25" in table