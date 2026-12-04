#!/usr/bin/env python3
"""Original programmatic SPARK artwork, rendered with antialiasing."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
root=Path(__file__).resolve().parent
S=4
im=Image.new("RGBA",(256*S,256*S))
d=ImageDraw.Draw(im)
def box(b,r,color,w):
    d.rounded_rectangle(tuple(int(v*S*2.56) for v in b),radius=int(r*S*2.56),outline=color,width=round(w*S*2.56))
def line(points,color,w):
    p=[(round(x*S*2.56),round(y*S*2.56)) for x,y in points]
    width=round(w*S*2.56)
    d.line(p,fill=color,width=width,joint="curve")
    for x,y in p:
        r=width/2
        d.ellipse((x-r,y-r,x+r,y+r),fill=color)
box((8,16,92,74),8,"#859de3",4)
box((27,30,73,60),3,"#859de3",3)
line([(30,33),(17,24),(17,34)],"#dc9bdc",4)
line([(17,24),(27,24)],"#dc9bdc",4)
line([(70,57),(83,66),(73,66)],"#dc9bdc",4)
line([(83,66),(83,56)],"#dc9bdc",4)
icon=im.resize((256,256),Image.Resampling.LANCZOS)
icon.save(root/"icon.png")
tile=Image.new("RGBA",(600,200),"#191b21")
tile.alpha_composite(icon.resize((176,176),Image.Resampling.LANCZOS),(12,12))
draw=ImageDraw.Draw(tile)
fontpath="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
font=ImageFont.truetype(fontpath,43)
draw.text((196,76),"Phone Projection",font=font,anchor="lm",fill="#f2f2f2")
draw.text((196,126),"Scaling",font=font,anchor="lm",fill="#f2f2f2")
tile.convert("RGB").save(root/"tile.png")
