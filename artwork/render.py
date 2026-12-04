#!/usr/bin/env python3
"""Owner-approved dusty rose adjustable canvas, drawn from vector geometry."""
from pathlib import Path
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont
import cairosvg
root=Path(__file__).resolve().parent
S=4
glyph="""<svg xmlns="http://www.w3.org/2000/svg" width="150" height="150" viewBox="0 0 150 150">
<rect width="150" height="150" rx="38" fill="#764653"/>
<rect x="20" y="20" width="110" height="110" rx="25" fill="none" stroke="#D3A3B5" stroke-width="6" stroke-dasharray="12 9"/>
<rect x="44" y="44" width="62" height="62" rx="16" fill="#F6E1E6"/>
<path d="M61 89L89 61M73 61H89V77M61 73V89H77" fill="none" stroke="#764653" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
def icon(size):
    return Image.open(BytesIO(cairosvg.svg2png(bytestring=glyph.encode(),output_width=size*S,output_height=size*S))).convert("RGBA")
im=Image.new("RGBA",(256*S,256*S))
im.alpha_composite(icon(224),(16*S,16*S))
im.resize((256,256),Image.Resampling.LANCZOS).save(root/"icon.png")
tile=Image.new("RGBA",(600*S,200*S),"#D3B9BC")
ImageDraw.Draw(tile).polygon([(410*S,200*S),(600*S,10*S),(600*S,200*S)],fill="#BFA3A8")
tile.alpha_composite(icon(150),(28*S,25*S))
layer=Image.new("RGBA",tile.size)
d=ImageDraw.Draw(layer)
for label,y,size,color,face in [
    ("Phone Projection",76,40,"#593841","DejaVuSans.ttf"),
    ("Scaling",129,60,"#764653","DejaVuSans-Bold.ttf")
]:
    f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/"+face,size*S)
    d.text((208*S,y*S),label,font=f,anchor="lm",fill=color)
b=layer.getbbox()
assert b[2]<=600*S
tile.alpha_composite(layer.crop(b),(b[0],(tile.height-(b[3]-b[1]))//2))
tile.resize((600,200),Image.Resampling.LANCZOS).convert("RGB").save(root/"tile.png")
