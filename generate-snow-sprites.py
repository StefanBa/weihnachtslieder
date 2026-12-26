"""Pre-render the existing four six-armed crystal styles, including six depth rows with baked blur."""
from pathlib import Path
from math import sin, cos, pi
from PIL import Image, ImageDraw, ImageFilter

cell = 96
sheet = Image.new("RGBA", (cell * 4, cell * 6))
arms = [
    [[(12,12),(12,2.4)],[(8.9,4.7),(12,7.8),(15.1,4.7)]],
    [[(12,12),(12,2.1)],[(9,4.2),(12,7.2),(15,4.2)],[(9.9,8.5),(12,10.6),(14.1,8.5)]],
    [[(12,12),(12,2.2)],[(9.2,5.8),(12,8.6),(14.8,5.8)],[(12,2.2),(10.6,4.9),(12,6.3),(13.4,4.9),(12,2.2)]],
    [[(12,12),(12,2.4)],[(9,6.1),(12,9.1),(15,6.1)],[(9.8,3.7),(12,5.9),(14.2,3.7)]],
]
palettes = [
    ["#7f9eae","#97afbb","#6f94aa","#88a9b9"],
    ["#7198ad","#83a7ba","#a0bccc","#6e96ad"],
    ["#a5b4bf","#b2bec6","#afbfc7","#9eafb9"],
    ["#b8c2c9","#c0c9cd","#b7c5cc","#c7cdd1"],
    ["#c3c9cf","#c1cacf","#c6ced2","#bbc5cc"],
    ["#cbd1d5","#c6ced3","#d0d4d7","#c5cdd1"],
]
for row,palette in enumerate(palettes):
    for col,segments in enumerate(arms):
        sprite = Image.new("RGBA",(cell,cell))
        draw = ImageDraw.Draw(sprite)
        width = [5,5,8,11,15,20][row]
        for i in range(6):
            angle = i*pi/3
            for line in segments:
                points = [(cell/2+3.45*((x-12)*cos(angle)-(y-12)*sin(angle)),cell/2+3.45*((x-12)*sin(angle)+(y-12)*cos(angle))) for x,y in line]
                draw.line(points,fill=palette[col],width=width,joint="curve")
                for x,y in points:
                    draw.ellipse((x-width/2,y-width/2,x+width/2,y+width/2),fill=palette[col])
        if row>=2:
            sprite=sprite.filter(ImageFilter.GaussianBlur([0,0,6.5,14,17,21][row]))
        sheet.paste(sprite,(col*cell,row*cell))
root = Path(__file__).resolve().parent
site_dir = root if (root/"index.html").is_file() else root.parent/"dist"
sheet.save(site_dir/"snow-crystals.png",optimize=True)
