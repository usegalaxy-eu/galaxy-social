"""Tests for hashtags at the start of a line (issue #791)."""
import pytest
from markdown import markdown

from lib.plugins.base import escape_hashtags_at_line_start, strip_markdown_formatting


@pytest.mark.parametrize(
    "text, expected",
    [
        ("#Galaxy release\nmore\n#UseGalaxy #OpenScience", "#Galaxy release\nmore\n#UseGalaxy #OpenScience"),
        ("text\n\n#UseGalaxy #GalaxyTraining", "text\n\n#UseGalaxy #GalaxyTraining"),
        ("> #tag in a quote", "> #tag in a quote"),
        ("- #tag in a list", "- #tag in a list"),
        ("1. #tag in a list", "1. #tag in a list"),
        ("#1 priority", "#1 priority"),
        ("text #mid line", "text #mid line"),
        ("\\#already escaped", "#already escaped"),
        # headings with a space after the # stay headings
        ("# Title\ntext", "Title\n\ntext"),
        ("## Sub", "Sub"),
    ],
)
def test_strip_markdown_keeps_hashtags(text, expected):
    assert strip_markdown_formatting(text) == expected


def test_matrix_html_keeps_hashtags_and_headings():
    assert markdown(escape_hashtags_at_line_start("#UseGalaxy")) == "<p>#UseGalaxy</p>"
    assert markdown(escape_hashtags_at_line_start("# Title")) == "<h1>Title</h1>"
    # hashtags from metadata are already escaped by the matrix plugin
    assert escape_hashtags_at_line_start("\\#UseGalaxy") == "\\#UseGalaxy"
