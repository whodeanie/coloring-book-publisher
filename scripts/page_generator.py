"""Procedural coloring page generator.

Renders mandala, geometric, and botanical SVGs at configurable complexity.
All pages are 1 bit (black on white) so they render cleanly when colored.
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass
from typing import Literal

Style = Literal["mandala", "geometric", "botanical", "mixed"]
Complexity = Literal["simple", "medium", "intricate"]

COMPLEXITY_PARAMS = {
    "simple": {"petals": 8, "rings": 3},
    "medium": {"petals": 12, "rings": 5},
    "intricate": {"petals": 20, "rings": 7},
}


@dataclass
class PagePlan:
    style: Style
    seed: int
    petals: int
    rings: int


def plan_pages(count: int, style: Style, complexity: Complexity, seed: int = 0) -> list[PagePlan]:
    rng = random.Random(seed)
    base = COMPLEXITY_PARAMS[complexity]
    plans: list[PagePlan] = []
    for i in range(count):
        page_style: Style = style
        if style == "mixed":
            page_style = rng.choice(["mandala", "geometric", "botanical"])
        plans.append(
            PagePlan(
                style=page_style,
                seed=rng.randint(0, 1_000_000),
                petals=base["petals"] + rng.randint(-2, 4),
                rings=base["rings"] + rng.randint(-1, 2),
            )
        )
    return plans


def render_mandala_svg(plan: PagePlan, size_px: int = 2400) -> str:
    rng = random.Random(plan.seed)
    cx = cy = size_px / 2
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size_px} {size_px}" width="{size_px}" height="{size_px}">'
    ]
    parts.append(f'<rect width="{size_px}" height="{size_px}" fill="white"/>')

    parts.append(f'<circle cx="{cx}" cy="{cy}" r="20" fill="black"/>')

    max_radius = size_px * 0.45
    petals = max(4, plan.petals)
    rings = max(2, plan.rings)

    for ring in range(rings):
        radius = (ring + 1) * (max_radius / rings) * 0.9
        offset = (180 / petals) if (ring % 2 == 1) else 0
        motif_size = radius * 0.35

        for i in range(petals):
            angle_deg = i * (360 / petals) + offset
            angle = math.radians(angle_deg)
            px = cx + radius * math.cos(angle)
            py = cy + radius * math.sin(angle)
            shape = rng.choice(["petal", "circle", "diamond", "teardrop"])
            parts.append(_motif(shape, px, py, motif_size, angle_deg))

        parts.append(
            f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" stroke="black" stroke-width="2"/>'
        )

    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{max_radius + 12}" fill="none" stroke="black" stroke-width="3"/>')
    parts.append("</svg>")
    return "".join(parts)


def render_geometric_svg(plan: PagePlan, size_px: int = 2400) -> str:
    rng = random.Random(plan.seed)
    cx = cy = size_px / 2
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size_px} {size_px}" width="{size_px}" height="{size_px}">',
        f'<rect width="{size_px}" height="{size_px}" fill="white"/>',
    ]
    sides = max(3, plan.petals)
    for ring in range(plan.rings):
        radius = (ring + 1) * (size_px * 0.4 / plan.rings)
        rotation = ring * (180 / sides) + rng.uniform(-10, 10)
        pts = []
        for i in range(sides):
            theta = math.radians(i * (360 / sides) + rotation)
            x = cx + radius * math.cos(theta)
            y = cy + radius * math.sin(theta)
            pts.append(f"{x:.1f},{y:.1f}")
        parts.append(f'<polygon points="{" ".join(pts)}" fill="none" stroke="black" stroke-width="3"/>')
    parts.append("</svg>")
    return "".join(parts)


def render_botanical_svg(plan: PagePlan, size_px: int = 2400) -> str:
    rng = random.Random(plan.seed)
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size_px} {size_px}" width="{size_px}" height="{size_px}">',
        f'<rect width="{size_px}" height="{size_px}" fill="white"/>',
    ]
    cx = size_px / 2
    cy = size_px / 2
    leaves = max(4, plan.petals)
    for i in range(leaves):
        angle = math.radians(i * (360 / leaves) + rng.uniform(-5, 5))
        length = size_px * 0.38
        ex = cx + length * math.cos(angle)
        ey = cy + length * math.sin(angle)
        ctrl_x = cx + (length * 0.55) * math.cos(angle + 0.3)
        ctrl_y = cy + (length * 0.55) * math.sin(angle + 0.3)
        parts.append(
            f'<path d="M {cx:.1f} {cy:.1f} Q {ctrl_x:.1f} {ctrl_y:.1f} {ex:.1f} {ey:.1f}" fill="none" stroke="black" stroke-width="3"/>'
        )
        parts.append(
            f'<ellipse cx="{ex:.1f}" cy="{ey:.1f}" rx="{length*0.18:.1f}" ry="{length*0.08:.1f}" '
            f'transform="rotate({math.degrees(angle):.1f} {ex:.1f} {ey:.1f})" '
            f'fill="none" stroke="black" stroke-width="3"/>'
        )
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="40" fill="none" stroke="black" stroke-width="3"/>')
    parts.append("</svg>")
    return "".join(parts)


def render_page(plan: PagePlan, size_px: int = 2400) -> str:
    if plan.style == "mandala":
        return render_mandala_svg(plan, size_px)
    if plan.style == "geometric":
        return render_geometric_svg(plan, size_px)
    if plan.style == "botanical":
        return render_botanical_svg(plan, size_px)
    return render_mandala_svg(plan, size_px)


def _motif(kind: str, cx: float, cy: float, size: float, rot_deg: float) -> str:
    if kind == "circle":
        return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size*0.4:.1f}" fill="none" stroke="black" stroke-width="2"/>'
    if kind == "diamond":
        return (
            f'<polygon points="{cx:.1f},{cy-size*0.5:.1f} {cx+size*0.3:.1f},{cy:.1f} '
            f'{cx:.1f},{cy+size*0.5:.1f} {cx-size*0.3:.1f},{cy:.1f}" '
            f'fill="none" stroke="black" stroke-width="2"/>'
        )
    if kind == "teardrop":
        return (
            f'<path d="M {cx:.1f} {cy-size*0.5:.1f} '
            f'C {cx+size*0.4:.1f} {cy-size*0.3:.1f}, {cx+size*0.4:.1f} {cy+size*0.3:.1f}, {cx:.1f} {cy+size*0.5:.1f} '
            f'C {cx-size*0.4:.1f} {cy+size*0.3:.1f}, {cx-size*0.4:.1f} {cy-size*0.3:.1f}, {cx:.1f} {cy-size*0.5:.1f} Z" '
            f'fill="none" stroke="black" stroke-width="2" transform="rotate({rot_deg:.1f} {cx:.1f} {cy:.1f})"/>'
        )
    return (
        f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{size*0.4:.1f}" ry="{size*0.18:.1f}" '
        f'transform="rotate({rot_deg:.1f} {cx:.1f} {cy:.1f})" fill="none" stroke="black" stroke-width="2"/>'
    )
