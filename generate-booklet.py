"""Generate sequential A5 pages two-up on single-sided A4 landscape, plus the HTML fallback."""
import json, re, subprocess, html, math, base64, io, sys
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import black, Color
from reportlab.graphics.barcode.qrencoder import QRCode, QRErrorCorrectLevel
from PIL import Image, ImageDraw
from fontTools.svgLib.path import parse_path
from fontTools.pens.recordingPen import RecordingPen
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'index.html'
MODES={
    'voice': ('Gesang', 'Weihnachtslieder-Gesang.pdf', 'singender-elch.png'),
    'piano': ('Klavier', 'Weihnachtslieder-A5-Broschuere.pdf', 'klavier-elch.png'),
    'guitar': ('Gitarre', 'Weihnachtslieder-Gitarre.pdf', 'gitarren-elch.png'),
}
if len(sys.argv)==1:
    for mode in MODES:
        subprocess.run([sys.executable,__file__,mode],check=True)
    sys.exit(0)
MODE=sys.argv[1]
LABEL,FILENAME,MOOSE=MODES[MODE]
PDF=ROOT/FILENAME
data=json.loads(subprocess.check_output(['node','-e',"""
const fs=require('fs'),vm=require('vm'),s=fs.readFileSync(process.argv[1],'utf8');
const mode=process.argv[2];
const data=s.slice(s.indexOf('const songs=['),s.indexOf('// Neue Lieder:'));
const order=s.slice(s.indexOf('const preferredSongOrder='),s.indexOf('songOrder.forEach'));
console.log(JSON.stringify(vm.runInNewContext(data+order+'songOrder.map(({song})=>({...song, verses: song.verses.map(v=>v.map(l=>'+(mode==='guitar'?'guitarLine(l,song)':'l')+'))}))')));
""",str(SOURCE),MODE],text=True))
if MODE=='voice':
    for song in data:
        song['verses']=[[re.sub(r'\[[^\]]+\]','',line) for line in verse] for verse in song['verses']]
fontdir=Path('/usr/share/fonts/truetype/artifacts/lato')
pdfmetrics.registerFont(TTFont('Book',str(fontdir/'Lato_400Regular.ttf')))
pdfmetrics.registerFont(TTFont('BookBold',str(fontdir/'Lato_700Bold.ttf')))
W,H=landscape(A4); PW=W/2; PH=H
BODY=11.5; CHORD=8.5; LEAD=22; GAP=8
X=16*mm; RIGHT=13*mm; TITLE_Y=181*mm; CONTENT_Y=165*mm; MIN_Y=19*mm
gray=Color(.35,.35,.35)
SITE_URL='https://stefanba.github.io/weihnachtslieder/'
QR_SIZE=36*mm
QR_BORDER=4
# Reuse the website's actual control symbols, rather than an approximate icon font.
CONTROLS=[('songSelect','Liedauswahl'),('fontSize','Grosse Schrift'),('snowToggle','Neige surprise')]
SITE_HTML=SOURCE.read_text()
def control_svg(button_id):
    button=re.search(r'<button[^>]*id="'+re.escape(button_id)+r'"[^>]*>(.*?)</button>',SITE_HTML,re.S).group(1)
    return re.search(r'<svg\b.*?</svg>',button,re.S).group(0)

qr=QRCode(None,QRErrorCorrectLevel.M)
qr.addData(SITE_URL)
qr.make()
qr_modules=qr.modules
qr_width=len(qr_modules)+2*QR_BORDER

def qr_png_data():
    scale=10
    img=Image.new('RGB',(qr_width*scale,qr_width*scale),'white')
    draw=ImageDraw.Draw(img)
    for y,row in enumerate(qr_modules,QR_BORDER):
        for x,dark in enumerate(row,QR_BORDER):
            if dark:
                draw.rectangle((x*scale,y*scale,(x+1)*scale-1,(y+1)*scale-1),fill='black')
    buf=io.BytesIO()
    img.save(buf,format='PNG')
    return 'data:image/png;base64,'+base64.b64encode(buf.getvalue()).decode('ascii')

def draw_qr(x,y):
    unit=QR_SIZE/qr_width
    c.setFillColor(black)
    for row,modules in enumerate(qr_modules,QR_BORDER):
        for col,dark in enumerate(modules,QR_BORDER):
            if dark:
                c.rect(x+col*unit,y+(qr_width-row-1)*unit,unit,unit,fill=1,stroke=0)
    c.linkURL(SITE_URL,(x,y,x+QR_SIZE,y+QR_SIZE),relative=1,thickness=0)


def draw_control(cx,cy,button_id,label):
    c.setStrokeColor(black);c.setLineWidth(.65)
    c.circle(cx,cy,4.2*mm,stroke=1,fill=0)
    svg=ET.fromstring(control_svg(button_id))
    size=5.8*mm
    c.saveState()
    c.translate(cx-size/2,cy+size/2);c.scale(size/24,-size/24)
    c.setStrokeColor(black);c.setLineWidth(float(svg.attrib.get('stroke-width','1.8')))
    c.setLineCap(1);c.setLineJoin(1)
    for element in svg:
        tag=element.tag.split('}')[-1]
        if tag=='circle':
            c.circle(float(element.attrib['cx']),float(element.attrib['cy']),float(element.attrib['r']),stroke=1,fill=0)
        elif tag=='path':
            pen=RecordingPen();parse_path(element.attrib['d'],pen)
            p=c.beginPath()
            for op,args in pen.value:
                if op=='moveTo':p.moveTo(*args[0])
                elif op=='lineTo':p.lineTo(*args[0])
                elif op=='curveTo':p.curveTo(*(v for point in args for v in point))
                elif op=='closePath':p.close()
            c.drawPath(p,stroke=1,fill=0)
    c.restoreState()
    text(cx+6.7*mm,cy-1.1*mm,label,10,'BookBold')

def wrap_chords(raw):
    # Each lyric syllable retains the exact chord anchor; wrap only between words.
    words=[]; current=[]; chord=None
    for token in re.split(r'(\[[^\]]+\]| +)',raw):
        if not token: continue
        if token.startswith('['):
            chord=token[1:-1]
        elif token.isspace():
            if current: words.append(current); current=[]
        else:
            current.append((chord or '',token))
            chord=None
    if current: words.append(current)
    rows=[]; row=[]; x=0
    space=pdfmetrics.stringWidth(' ','Book',BODY)
    for word in words:
        units=[]; width=0
        for j,(chord,lyric) in enumerate(word):
            lw=pdfmetrics.stringWidth(lyric,'Book',BODY)
            names=chord.split('→') if chord else ['']
            cw=0
            for k,name in enumerate(names):
                units.append((width+cw,name,lyric if k==0 else ''))
                cw+=pdfmetrics.stringWidth(name,'BookBold',CHORD)
                if k+1<len(names):cw+=2.5
            gap=2.5 if chord and j+1<len(word) and word[j+1][0] else 0
            w=max(lw,cw+gap if chord else 0)
            width+=w
        if row and x+space+width>PW-X-RIGHT:
            rows.append(row);row=[];x=0
        if row:x+=space
        row.extend((x+dx,ch,ly) for dx,ch,ly in units)
        x+=width
    if row:rows.append(row)
    return rows
pages=[{'kind':'cover'},{'kind':'index'}]
toc=[]
for number,song in enumerate(data,1):
    stanzas=[(i+1,[line for raw in stanza for line in wrap_chords(raw)]) for i,stanza in enumerate(song['verses'])]
    toc.append((number,song['title'],len(pages)+1))
    chunk=[]; y=CONTENT_Y; continued=False
    for stanza in stanzas:
        height=len(stanza[1])*LEAD
        if chunk and y-height<MIN_Y:
            pages.append(dict(kind='song',number=number,title=song['title'],key=song['key'],capo=song['capo'],continued=continued,verses=chunk))
            y=CONTENT_Y;chunk=[];continued=True
        if y-height<MIN_Y:raise ValueError(f'Stanza too long: {song["title"]}')
        chunk.append(stanza);y-=height+GAP
    pages.append(dict(kind='song',number=number,title=song['title'],key=song['key'],capo=song['capo'],continued=continued,verses=chunk))
# Two consecutive A5 pages per A4 sheet, for cutting and stapling.
while len(pages)%2:pages.append({'kind':'blank'})
N=len(pages)
pairs=[(i,i+1) for i in range(1,N+1,2)]
assert [n for pair in pairs for n in pair]==list(range(1,N+1))
c=canvas.Canvas(str(PDF),pagesize=(W,H),pageCompression=1)
c.setTitle(f'Weihnachtslieder – {LABEL} (A5, 2 auf 1)')
c.setAuthor('Weihnachtslieder')
c.setViewerPreference('PrintScaling','None')
c.setViewerPreference('Duplex','Simplex')

def line(x1,y1,x2,y2,weight=.55,color=black):
    c.setStrokeColor(color);c.setLineWidth(weight);c.line(x1,y1,x2,y2)
def star(x,y,r):
    pts=[(x+math.sin(i*math.pi/5)*r*(1 if i%2==0 else .43),y+math.cos(i*math.pi/5)*r*(1 if i%2==0 else .43)) for i in range(10)]
    p=c.beginPath();p.moveTo(*pts[0])
    for pt in pts[1:]:p.lineTo(*pt)
    p.close();c.setStrokeColor(black);c.setLineWidth(.8);c.drawPath(p)
def sprig(x,y,mirror=1):
    c.saveState();c.translate(x,y);c.scale(mirror,1)
    line(0,0,32,0,.6)
    for i in range(4):
        q=6+i*6
        line(q,0,q-5,6,.55);line(q,0,q-5,-6,.55)
    c.restoreState()
def ornament(y):
    star(PW/2,y,4);sprig(PW/2-11,y,-1);sprig(PW/2+11,y,1)
def tree(cx,cy,scale=1):
    c.saveState();c.translate(cx,cy);c.scale(scale,scale)
    c.setStrokeColor(black);c.setLineWidth(1.2);c.setLineJoin(1)
    p=c.beginPath();pts=[(0,88),(-22,57),(-13,57),(-34,32),(-23,32),(-50,0),(-9,0),(-9,-13),(9,-13),(9,0),(50,0),(23,32),(34,32),(13,57),(22,57),(0,88)]
    p.moveTo(*pts[0])
    for pt in pts[1:]:p.lineTo(*pt)
    p.close();c.drawPath(p)
    for x,y in [(-7,60),(6,49),(-15,33),(15,20),(-23,12),(1,17)]:
        c.setLineWidth(.7);c.circle(x,y,1.6,stroke=1,fill=0)
    star(0,101,7);c.restoreState()
def text(x,y,t,size=BODY,font='Book',center=False,color=black):
    c.setFillColor(color);c.setFont(font,size)
    (c.drawCentredString if center else c.drawString)(x,y,t)
def footer(n):
    ornament(12.5*mm)
    text(PW/2,7.3*mm,str(n),8,center=True,color=gray)
def draw_page(page,n):
    kind=page['kind']
    if kind=='cover':
        c.setStrokeColor(black);c.setLineWidth(.75);c.roundRect(12*mm,12*mm,PW-24*mm,PH-24*mm,2*mm,stroke=1,fill=0)
        ornament(194*mm)
        text(PW/2,174*mm,'Weihnachtslieder',29,'BookBold',True)
        text(PW/2,165*mm,LABEL,15,'BookBold',True)
        c.drawImage(str(ROOT/MOOSE),(PW-84*mm)/2,78*mm,84*mm,84*mm,preserveAspectRatio=True,anchor='c')
        # Compact frameless group, centred by its visible content.
        quiet=QR_BORDER*QR_SIZE/qr_width
        visible=QR_SIZE-2*quiet
        label_width=max(pdfmetrics.stringWidth(label,'BookBold',10) for _,label in CONTROLS)
        content_width=visible+8*mm+8.4*mm+2.5*mm+label_width
        left=(PW-content_width)/2
        qr_x,qr_y=left-quiet,31*mm
        icon_x=left+visible+8*mm+4.2*mm
        text(qr_x+QR_SIZE/2,28*mm,'Online öffnen',10,'BookBold',True)
        draw_qr(qr_x,qr_y)
        icon_top=qr_y+QR_SIZE-quiet
        for i,(button_id,label) in enumerate(CONTROLS):
            draw_control(icon_x,icon_top-4.2*mm-i*(visible-8.4*mm)/2,button_id,label)
        ornament(17*mm)
    elif kind=='back':
        ornament(111*mm);text(PW/2,98*mm,'Frohe Weihnachten',17,'BookBold',True);tree(PW/2,59*mm,.45)
    elif kind=='index':
        ornament(195*mm);text(X,179*mm,'Liedverzeichnis',21,'BookBold')
        y=165*mm
        for number,title,p in toc:
            text(X,y,f'{number}.',10,'BookBold')
            text(X+10*mm,y,title,12)
            c.setFont('Book',11);c.setFillColor(gray);c.drawRightString(PW-RIGHT,y,str(p))
            line(X,y-5,PW-RIGHT,y-5,.3,Color(.7,.7,.7));y-=30
        footer(n)
    elif kind=='song':
        ornament(195*mm)
        text(X,174*mm,page['key'],9,'Book',color=gray)
        if MODE=='guitar':
            c.setFont('BookBold',9);c.setFillColor(gray);c.drawRightString(PW-RIGHT,174*mm,f'Capo {page["capo"]}' if page['capo'] else 'Ohne Capo')
        title=f'{page["number"]}. {page["title"]}'
        if page['continued']:title+=' (Fortsetzung)'
        size=20
        while pdfmetrics.stringWidth(title,'BookBold',size)>PW-X-RIGHT:size-=.5
        text(X,TITLE_Y,title,size,'BookBold')
        line(X,TITLE_Y-8,PW-RIGHT,TITLE_Y-8,.55)
        y=CONTENT_Y
        for vi,ls in page['verses']:
            text(X-5*mm,y,str(vi),8.5,'BookBold',color=gray)
            for ln in ls:
                for dx,ch,ly in ln:
                    if ch:text(X+dx,y+11,ch,CHORD,'BookBold')
                    text(X+dx,y,ly)
                y-=LEAD
            y-=GAP
        assert y+GAP>=MIN_Y-1
        footer(n)

for left,right in pairs:
    for side,n in enumerate((left,right)):
        c.saveState();c.translate(side*PW,0);draw_page(pages[n-1],n);c.restoreState()
    # Fine crop marks at the top and bottom of the centre cut.
    line(PW,3*mm,PW,7*mm,.4,gray)
    line(PW,H-7*mm,PW,H-3*mm,.4,gray)
    c.showPage()
c.save()
print(f'{N} logical A5 pages, {len(pairs)} single-sided A4 sheets, placement {pairs}')
for n,p in enumerate(pages,1):print(n,p['kind'],p.get('title',''),[v[0] for v in p.get('verses',[])])
if MODE!='piano':sys.exit(0)
# A fixed browser-print fallback with the same logical order and verse breaks.
esc=html.escape
orn='<span class="book-ornament" aria-hidden="true">✧</span>'
def markup(page,n):
    kind=page['kind']
    if kind=='cover':
        controls=''.join(f'<div class="book-control"><span class="book-control-icon">{control_svg(button_id)}</span><span>{label}</span></div>' for button_id,label in CONTROLS)
        body=f'<div class="book-cover">{orn}<h1>Weihnachtslieder</h1><p>{LABEL}</p><img class="book-moose" src="{MOOSE}" alt="Klavierspielender Elch mit Zipfelmütze"><div class="book-online"><a class="book-qr" href="{SITE_URL}"><img src="{qr_png_data()}" alt="QR-Code zur Website"><span class="book-online-title">Online öffnen</span></a><div class="book-controls">{controls}</div></div>{orn}</div>'
    elif kind=='back':body=f'<div class="book-back">{orn}<h2>Frohe Weihnachten</h2>{orn}</div>'
    elif kind=='index':
        body=f'{orn}<h2>Liedverzeichnis</h2><ol class="book-toc">'+''.join(f'<li><span>{i}. {esc(t)}</span><span>{num}</span></li>' for i,t,num in toc)+'</ol>'
    elif kind=='song':
        title=f'{page["number"]}. {page["title"]}'+(' (Fortsetzung)' if page['continued'] else '')
        body=f'{orn}<span class="book-key">{esc(page["key"])}</span><h2>{esc(title)}</h2>'+''.join(f'<div class="book-verse"><small>{v}</small><div>'+''.join('<div class="book-chord-line">'+''.join(f'<span class="book-segment" style="left:{dx:.3f}pt"><b>{esc(ch)}</b><span>{esc(ly)}</span></span>' for dx,ch,ly in l)+'</div>' for l in ls)+'</div></div>' for v,ls in page['verses'])
    else:body=''
    if kind in ('song','index'):body+=f'<div class="book-folio">{orn}{n}</div>'
    return f'<section class="book-leaf book-{kind}">{body}</section>'
block='<div id="printSongs" aria-hidden="true">'+''.join('<div class="book-sheet">'+''.join(markup(pages[n-1],n) for n in pair)+'</div>' for pair in pairs)+'</div>'
source=SOURCE.read_text()
source=re.sub(r'<div id="printSongs"(?: aria-hidden="true")?>.*?</div>(?=\s*<button id="snowToggle")',lambda _:block,source,flags=re.S)
SOURCE.write_text(source)
