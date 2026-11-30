"""Render every figures/*.pdf to figures_png/*.png (200 dpi) so figures can be inspected or pasted into the report."""
import glob
import os

import pymupdf

os.makedirs("figures_png", exist_ok=True)
for f in sorted(glob.glob("figures/*.pdf")):
    out = os.path.join("figures_png", os.path.basename(f)[:-4] + ".png")
    pymupdf.open(f)[0].get_pixmap(dpi=200).save(out)
print(f"rendered {len(glob.glob('figures/*.pdf'))} figures to figures_png/")
