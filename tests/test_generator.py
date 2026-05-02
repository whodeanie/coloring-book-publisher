"""Tests for page generator and PDF assembler."""
import re

from scripts.page_generator import plan_pages, render_page
from scripts.pdf_assembler import assemble, validate_trim


def test_plan_pages_count():
    plans = plan_pages(10, "mandala", "medium", seed=1)
    assert len(plans) == 10


def test_plan_pages_mixed_distributes_styles():
    plans = plan_pages(60, "mixed", "medium", seed=42)
    styles = {p.style for p in plans}
    assert styles.issubset({"mandala", "geometric", "botanical"})
    assert len(styles) >= 2


def test_render_page_returns_svg():
    plan = plan_pages(1, "mandala", "intricate", seed=7)[0]
    svg = render_page(plan)
    assert svg.startswith("<svg")
    assert svg.endswith("</svg>")
    assert 'fill="white"' in svg


def test_render_geometric_has_polygons():
    plan = plan_pages(1, "geometric", "medium", seed=2)[0]
    svg = render_page(plan)
    assert "<polygon" in svg


def test_render_botanical_has_curves():
    plan = plan_pages(1, "botanical", "medium", seed=3)[0]
    svg = render_page(plan)
    assert "<path" in svg


def test_validate_trim_known_value():
    assert validate_trim("8.5x11") == (8.5, 11.0)


def test_validate_trim_unknown_raises():
    try:
        validate_trim("wat")
    except ValueError as e:
        assert "Unknown KDP trim" in str(e)
    else:
        raise AssertionError("expected ValueError")


def test_assemble_includes_cover_and_toc():
    plans = plan_pages(5, "mandala", "simple", seed=10)
    svgs = [render_page(p) for p in plans]
    book = assemble("Test Book", "Tester", svgs)
    assert book.page_count == 7
    assert b"%PDF-1.7" in book.pdf_bytes
    assert book.width_pt == 8.5 * 72
    assert book.height_pt == 11.0 * 72


def test_assemble_warns_on_low_dpi():
    plans = plan_pages(2, "mandala", "simple", seed=11)
    svgs = [render_page(p) for p in plans]
    book = assemble("LowDPI", "Tester", svgs, dpi=150)
    assert any("DPI" in w for w in book.warnings)
