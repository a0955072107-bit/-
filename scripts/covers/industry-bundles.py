"""行業組合包封面（1920x1080）和縮圖（1000x1000）：同行業 2～3 款的單款封面並排。
用法：python3 scripts/covers/industry-bundles.py  → sales/covers/en/<名稱>-bundle-cover.png、-bundle-thumb.png"""
from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; S='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
SETS={'clinic':(['clinic','dental','tcm'],'Clinic Website Templates'),
      'salon':(['beauty','hair','barber'],'Salon & Barber Website Templates'),
      'restaurant':(['restaurant','canton'],'Restaurant Website Templates'),
      'tutoring':(['education','tutor'],'Tutoring Center Website Templates')}
BG=(246,242,234); EDGE=(205,198,186)
def card(c,d,s,x,y,w):
    h=int(w*1080/1920); im=Image.open(f'sales/covers/en/{s}-cover.png').convert('RGB').resize((w,h),Image.LANCZOS)
    d.rectangle((x-3,y-3,x+w+2,y+h+2),fill=EDGE); c.paste(im,(x,y)); return h
def fit(d,text,font_path,size,maxw):
    while d.textlength(text,font=ImageFont.truetype(font_path,size))>maxw: size-=2
    return ImageFont.truetype(font_path,size)
for k,(v,title) in SETS.items():
    n=len(v); sub=f'{"3" if n==3 else "2"} styles  ·  English, Chinese & Japanese  ·  one-time purchase'
    # cover
    W,H=1920,1080; c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.text((W//2,130),title,font=fit(d,title,B,88,1800),fill=(28,28,28),anchor='mm')
    d.text((W//2,225),sub,font=ImageFont.truetype(S,40),fill=(95,90,82),anchor='mm')
    gap=36; w=(W-80-gap*(n-1))//n; h=int(w*1080/1920); y=300+(H-300-h)//2-20
    for i,s in enumerate(v): card(c,d,s,40+i*(w+gap),y,w)
    c.save(f'sales/covers/en/{k}-bundle-cover.png',optimize=True)
    # square thumb
    W=H=1000; t=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(t)
    d.text((W//2,95),title.replace(' Website Templates',''),font=fit(d,title,B,72,900),fill=(28,28,28),anchor='mm')
    d.text((W//2,170),f'{n} website templates',font=ImageFont.truetype(S,40),fill=(95,90,82),anchor='mm')
    w=440; h=int(w*1080/1920); gx=(W-2*w-40)//2
    pos=[(gx,260),(gx+w+40,260)] + ([((W-w)//2,260+h+40)] if n==3 else [])
    if n==2: w=620; h=int(w*1080/1920); pos=[((W-w)//2,230),((W-w)//2,230+h+30)]
    for s,(x,y) in zip(v,pos): card(t,d,s,x,y,w)
    t.save(f'sales/covers/en/{k}-bundle-thumb.png',optimize=True)
    print(k)
