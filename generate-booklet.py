"""Generate the fixed A4 landscape imposition and browser print fallback from the song data."""
import json, re, subprocess, html, math
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import black, Color

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'index.html'
PDF=ROOT/'Weihnachtslieder-A5-Broschuere.pdf'
data=json.loads(subprocess.check_output(['node','-e',"""
const fs=require('fs'),vm=require('vm'),s=fs.readFileSync(process.argv[1],'utf8');
const data=s.slice(s.indexOf('const songs=['),s.indexOf('// Neue Lieder:'));
const order=s.slice(s.indexOf('const preferredSongOrder='),s.indexOf('songOrder.forEach'));
console.log(JSON.stringify(vm.runInNewContext(data+order+'songOrder.map(({song})=>song)')));
""",str(SOURCE)],text=True))
fontdir=Path('/usr/share/fonts/truetype/artifacts/lato')
pdfmetrics.registerFont(TTFont('Book',str(fontdir/'Lato_400Regular.ttf')))
pdfmetrics.registerFont(TTFont('BookBold',str(fontdir/'Lato_700Bold.ttf')))
W,H=landscape(A4); PW=W/2; PH=H
BODY=12; LEAD=15; GAP=11
X=16*mm; RIGHT=13*mm; TITLE_Y=181*mm; CONTENT_Y=168*mm; MIN_Y=19*mm
gray=Color(.35,.35,.35)

def clean(line): return re.sub(r'\[[^\]]+\]','',line)
def wrap(line):
    words=line.split(' '); out=[]; row=''
    for word in words:
        candidate=(row+' '+word).strip() if row else word
        if row and pdfmetrics.stringWidth(candidate,'Book',BODY)>PW-X-RIGHT:
            out.append(row); row=word
        else: row=candidate
    out.append(row)
    return out
pages=[{'kind':'cover'},{'kind':'index'}]
toc=[]
for number,song in enumerate(data,1):
    stanzas=[(i+1,[line for raw in stanza for line in wrap(clean(raw))]) for i,stanza in enumerate(song['verses'])]
    toc.append((number,song['title'],len(pages)+1))
    chunk=[]; y=CONTENT_Y; continued=False
    for stanza in stanzas:
        height=len(stanza[1])*LEAD
        if chunk and y-height<MIN_Y:
            pages.append(dict(kind='song',number=number,title=song['title'],continued=continued,verses=chunk))
            y=CONTENT_Y;chunk=[];continued=True
        if y-height<MIN_Y:raise ValueError(f'Stanza too long: {song["title"]}')
        chunk.append(stanza);y-=height+GAP
    pages.append(dict(kind='song',number=number,title=song['title'],continued=continued,verses=chunk))
while (len(pages)+1)%4:pages.append({'kind':'blank'})
pages.append({'kind':'back'})
N=len(pages)
pairs=[]
for i in range(N//4):
    pairs.extend([(N-2*i,1+2*i),(2+2*i,N-1-2*i)])
assert sorted(n for pair in pairs for n in pair)==list(range(1,N+1))
c=canvas.Canvas(str(PDF),pagesize=(W,H),pageCompression=1)
c.setTitle('Weihnachtslieder – A5-Broschüre')
c.setAuthor('Weihnachtslieder')
c.setViewerPreference('PrintScaling','None')
c.setViewerPreference('Duplex','DuplexFlipShortEdge')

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
        tree(PW/2,130*mm,1.12)
        text(PW/2,112*mm,'Weihnachtslieder',28,'BookBold',True)
        text(PW/2,97*mm,'Zum gemeinsamen Singen',13,center=True)
        line(PW/2-20*mm,88*mm,PW/2+20*mm,88*mm,.55)
        text(PW/2,77*mm,f'{len(data)} Weihnachtslieder',11,center=True)
        ornament(27*mm)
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
                text(X,y,ln);y-=LEAD
            y-=GAP
        assert y+GAP>=MIN_Y-1
        footer(n)

for left,right in pairs:
    for side,n in enumerate((left,right)):
        c.saveState();c.translate(side*PW,0);draw_page(pages[n-1],n);c.restoreState()
    c.showPage()
c.save()
print(f'{N} logical A5 pages, {len(pairs)} A4 sides, {N//4} sheets, imposition {pairs}')
for n,p in enumerate(pages,1):print(n,p['kind'],p.get('title',''),[v[0] for v in p.get('verses',[])])
# A fixed browser-print fallback with the same logical order and verse breaks.
esc=html.escape
orn='<span class="book-ornament" aria-hidden="true">✧</span>'
def markup(page,n):
    kind=page['kind']
    if kind=='cover': body=f'<div class="book-cover">{orn}<div class="book-tree" aria-hidden="true">☆</div><h1>Weihnachtslieder</h1><p>Zum gemeinsamen Singen</p><p>{len(data)} Weihnachtslieder</p>{orn}</div>'
    elif kind=='back':body=f'<div class="book-back">{orn}<h2>Frohe Weihnachten</h2>{orn}</div>'
    elif kind=='index':
        body=f'{orn}<h2>Liedverzeichnis</h2><ol class="book-toc">'+''.join(f'<li><span>{i}. {esc(t)}</span><span>{num}</span></li>' for i,t,num in toc)+'</ol>'
    elif kind=='song':
        title=f'{page["number"]}. {page["title"]}'+(' (Fortsetzung)' if page['continued'] else '')
        body=f'{orn}<h2>{esc(title)}</h2>'+''.join(f'<div class="book-verse"><small>{v}</small><div>'+''.join(f'<div>{esc(l)}</div>' for l in ls)+'</div></div>' for v,ls in page['verses'])
    else:body=''
    if kind in ('song','index'):body+=f'<div class="book-folio">{orn}{n}</div>'
    return f'<section class="book-leaf book-{kind}">{body}</section>'
block='<div id="printSongs" aria-hidden="true">'+''.join('<div class="book-sheet">'+''.join(markup(pages[n-1],n) for n in pair)+'</div>' for pair in pairs)+'</div>'
source=SOURCE.read_text()
source=re.sub(r'<div id="printSongs"(?: aria-hidden="true")?>.*?</div>(?=\s*<button id="snowToggle")',lambda _:block,source,flags=re.S)
SOURCE.write_text(source)
