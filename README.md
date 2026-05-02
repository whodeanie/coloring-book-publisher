# coloring-book-publisher

A Claude Agent SDK skill that generates a print ready coloring book PDF from a single topic and a few flags.

## What it does

Give it a topic and a style. It plans 30 procedurally generated coloring pages, renders each one as a 1 bit SVG at 300 DPI, assembles them into a KDP compliant PDF with a cover and table of contents, and emits a listing JSON ready for upload to KDP or Etsy.

## Why it exists

Manually laying out a coloring book in InDesign is hours of work per book. With this skill, the same book takes about a minute. The pattern: deterministic procedural rendering for the art, schema validated PDF assembly, optional Claude calls only for cover copy and SEO metadata.

## Quick start

```bash
pip install -e .
build-coloring-book --topic "tropical flowers" --style botanical --pages 30 --trim 8.5x11
```

Output:

```
output/tropical_flowers_coloring_book.pdf
output/tropical_flowers_listing.json
```

## Inputs

| Flag | Default | Notes |
|---|---|---|
| `--topic` | required | Used for cover and SEO copy. |
| `--style` | `mandala` | One of `mandala`, `geometric`, `botanical`, `mixed`. |
| `--complexity` | `medium` | One of `simple`, `medium`, `intricate`. |
| `--pages` | `30` | Number of coloring pages, excluding cover and TOC. |
| `--trim` | `8.5x11` | KDP trim. See `references/kdp_trim_specs.md`. |
| `--seed` | `0` | Deterministic seed for repeatable books. |

## Outputs

- A PDF at the requested KDP trim, 300 DPI.
- A listing JSON with title, subtitle, description, keywords, BISAC categories.

## How it fits the Claude Agent SDK skill pattern

`SKILL.md` declares the conversational entry points. The procedural generator is fully deterministic so the model never has to guess geometry, only generate copy and decide a topic. The four stage loop is: plan, render, assemble, validate. Validation refuses to write the PDF if DPI or trim drift from spec.

## Developing

```bash
pip install -e ".[dev]"
pytest -v
```

## License

MIT.

## Author

Kerry Dean Jr. github.com/whodeanie
