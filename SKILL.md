---
name: coloring-book-publisher
description: Generate a print ready coloring book PDF from a topic and style brief. Procedural mandala and line art pages, KDP compliant trim and bleed, cover, table of contents. Use when the user asks for a coloring book, mandala book, or printable activity book ready for KDP or Etsy.
allowed_tools: [Read, Write, Bash]
---

# Coloring Book Publisher

Build a print ready coloring book PDF you can upload directly to KDP or Etsy. Procedural line art, configurable complexity, single page tested at 300 DPI, KDP trim 8.5 by 11.

## When to use

- The user asks for a coloring book or mandala book.
- The user wants a print on demand activity book.
- The user provides a topic (botanical, geometric, holiday, etc.) and wants a full PDF.

## Inputs

- `topic`: short string, used for cover and SEO copy.
- `style`: `mandala`, `geometric`, `botanical`, `mixed`. Default `mandala`.
- `complexity`: `simple`, `medium`, `intricate`. Default `medium`.
- `pages`: number of coloring pages. Default 30.
- `trim`: KDP trim string, e.g. `8.5x11`. Default `8.5x11`.

## Stages

1. Validate inputs and trim against KDP spec (references/kdp_trim_specs.md).
2. Generate page plans: motif, petal counts, ring depth per page.
3. Render each page as 1 bit SVG, convert to high contrast PNG at 300 DPI.
4. Assemble PDF: front cover, copyright page, table of contents, pages, back cover.
5. Validate DPI, bleed, and page count. Refuse to write if any check fails.

## Outputs

- `output/{topic}_coloring_book.pdf`, KDP compliant, print ready.
- `output/{topic}_listing.json`, title, description, keywords for upload.
- `output/preview/{topic}_thumbs/`, thumbnails for the listing image grid.

## Conversational entry

When the user says any of:
- "Make a coloring book about X"
- "Generate 30 mandalas for KDP"
- "Print ready coloring pages on Y"

Run `python -m scripts.build_book --topic "X" --style mandala --pages 30`.
