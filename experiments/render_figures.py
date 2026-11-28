"""Rasterize the reconstructed SVGs without changing the source files."""
from pathlib import Path
import cairosvg
root=Path(__file__).resolve().parents[1]
output=root/"figures"/"png"
output.mkdir(exist_ok=True)
for p in sorted((root/"figures").glob("*.svg")):
    cairosvg.svg2png(url=str(p),write_to=str(output/(p.stem+".png")),scale=2)
print("Rendered",len(list(output.glob("*.png"))),"PNG figures")
