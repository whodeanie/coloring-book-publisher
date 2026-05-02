"""CLI entry point. Build a coloring book PDF from topic, style, complexity, page count."""
from __future__ import annotations

import argparse
import json
import os

from .page_generator import plan_pages, render_page
from .pdf_assembler import assemble, write_to


def build(
    topic: str,
    style: str = "mandala",
    complexity: str = "medium",
    pages: int = 30,
    trim: str = "8.5x11",
    seed: int = 0,
    out_dir: str = "output",
) -> dict:
    plans = plan_pages(pages, style, complexity, seed)  # type: ignore[arg-type]
    svgs = [render_page(p) for p in plans]
    title = f"{topic.title()} Coloring Book"
    book = assemble(title=title, author="Kerry Dean Jr", svgs=svgs, trim=trim)

    safe = topic.lower().replace(" ", "_")
    pdf_path = os.path.join(out_dir, f"{safe}_coloring_book.pdf")
    write_to(pdf_path, book)

    listing = {
        "title": title,
        "subtitle": f"{pages} hand drawn {style} pages for adults and kids",
        "description": (
            f"A {pages} page printable {style} coloring book on {topic}. "
            f"KDP {trim} trim, 300 DPI, single sided pages designed to color through without bleed."
        ),
        "keywords": [topic, "coloring book", style, "adult coloring", "stress relief", "printable"],
        "categories": ["Crafts, Hobbies & Home / Crafts & Hobbies / Coloring Books"],
        "trim": trim,
        "page_count": book.page_count,
    }
    listing_path = os.path.join(out_dir, f"{safe}_listing.json")
    os.makedirs(out_dir, exist_ok=True)
    with open(listing_path, "w", encoding="utf-8") as f:
        json.dump(listing, f, indent=2)

    return {
        "pdf": pdf_path,
        "listing": listing_path,
        "page_count": book.page_count,
        "warnings": book.warnings,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Build a print ready coloring book PDF.")
    ap.add_argument("--topic", required=True, help="Book topic, used for cover and SEO copy.")
    ap.add_argument("--style", default="mandala", choices=["mandala", "geometric", "botanical", "mixed"])
    ap.add_argument("--complexity", default="medium", choices=["simple", "medium", "intricate"])
    ap.add_argument("--pages", type=int, default=30)
    ap.add_argument("--trim", default="8.5x11")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out-dir", default="output")
    args = ap.parse_args()

    result = build(args.topic, args.style, args.complexity, args.pages, args.trim, args.seed, args.out_dir)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
