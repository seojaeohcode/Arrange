"""Compose the real before/after panel from captured rows, preserving all groups."""
from pathlib import Path
import json
from PIL import Image,ImageDraw,ImageFont
d=Path(__file__).resolve().parent
read=lambda n:json.loads((d/n).read_text())
def fit(i,w):return i.resize((w,round(i.height*w/i.width)),Image.Resampling.LANCZOS)
font=ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',40,index=1)
def column(key):
 im=Image.open(d/(key+'.png')).convert('RGB')
 groups=read(key+'-geometry.json')
 display=Image.open(d/'display-after.png').convert('RGB') if key=='after' else None
 out=[];ref_url=read('../web10/pages.json')[2]['url']
 def row(a,b):return fit(im.crop((44*3,round(a*3),363*3,round(b*3))),947)
 if key=='before':out.append(row(61,102))
 for g in groups:
  _,a,_,b=g['header']
  if display is not None:
   label=next(v for v in read('display-after-geometry.json') if v['header']==g['header'])
   assert label['cards']==g['cards'] and label['rows']==g['rows']
   assert label['label'].replace(' ','')==g['label'].replace(' ','')
   if label['label']!=g['label']:
    # Only replace the category-name text rectangle. Cards and the rest of the
    # header remain the pixels captured when the user action finished.
    x,y,right,bottom=label['label_box']
    bounds=(int(x*3),int(y*3),int(right*3+1),int(bottom*3+1))
    im.paste(display.crop(bounds),bounds)
  out.append(row(a+1,b-1))
  for rect,card in zip(g['rows'],g['cards'],strict=True):
   _,a,_,b=rect;tile=row(a+5,b-2)
   if card[1]==ref_url:
    side=ImageDraw.Draw(tile);side.rounded_rectangle((3,2,tile.width-4,tile.height-3),radius=14,outline='#12685B',width=9)
   out.append(tile)
 assert sum(len(g['cards']) for g in groups)==10
 return out
both=[column(x) for x in ['before','after']]
tabs=fit(Image.open(d/'tabs.png').convert('RGB'),1960)
top=tabs.height+76;canvas=Image.new('RGB',(1960,top+max(sum(im.height for im in col) for col in both)+4),'white')
canvas.paste(tabs,(0,0));dr=ImageDraw.Draw(canvas)
for x,items,label in [(0,both[0],'(가) 정리 전'),(1010,both[1],'(나) 정리 후')]:
 dr.text((x,tabs.height+8),label,fill='#213635',font=font)
 y=top
 for im in items:canvas.paste(im,(x,y));y+=im.height
canvas.save(d/'figure3.png')
print(canvas.size,round(141*canvas.height/canvas.width,3))
