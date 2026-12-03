"""Dump every slide of the team presentation so the script can follow it."""

from __future__ import annotations

import sys
from pathlib import Path

from pptx import Presentation
from pptx.util import Emu

SOURCE = Path(r"C:\Users\谭皓文\Pictures\Household_Electricity_Presentation.pptx")


def text_of(shape) -> list[str]:
    """Return every non-empty text line inside a shape, including tables."""
    lines: list[str] = []
    if shape.has_table:
        for row in shape.table.rows:
            cells = [cell.text.strip().replace("\n", " / ") for cell in row.cells]
            cells = [cell for cell in cells if cell]
            if cells:
                lines.append(" | ".join(cells))
        return lines
    if shape.has_text_frame:
        for paragraph in shape.text_frame.paragraphs:
            line = "".join(run.text for run in paragraph.runs).strip()
            if line:
                lines.append(line)
    return lines


def main() -> None:
    """Print the structure of the deck."""
    presentation = Presentation(str(SOURCE))
    width = presentation.slide_width / Emu(914400)
    height = presentation.slide_height / Emu(914400)
    print(f"file    : {SOURCE.name}")
    print(f"slides  : {len(presentation.slides)}")
    print(f"size    : {width:.2f} x {height:.2f} in")
    print("=" * 78)
    for index, slide in enumerate(presentation.slides, 1):
        print(f"\n--- SLIDE {index} ---")
        for shape in slide.shapes:
            kind = shape.shape_type
            label = f"[{kind}]"
            lines = text_of(shape)
            if not lines:
                if shape.has_text_frame and shape.text_frame.text.strip():
                    lines = [shape.text_frame.text.strip()]
            if lines:
                for line in lines:
                    print(f"  {label} {line}")
        if slide.has_notes_slide:
            notes = slide.notes_slide.notes_text_frame.text.strip()
            if notes:
                print(f"  NOTES: {notes[:600]}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
