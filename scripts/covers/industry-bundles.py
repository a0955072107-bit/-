"""行業組合包封面：把同行業 2～3 款的封面並排成一張 1920x1080。
用法：python3 scripts/covers/industry-bundles.py"""
from PIL import Image, ImageDraw, ImageFont
B='/usr/share/fonts/opentype/inter/Inter-Bold.otf'; S='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
SETS={'clinic':(['clinic','dental','tcm'],'Clinic Website Templates','3 styles'),
      'salon':(['beauty','hair','barber'],'Salon & Barber Website Templates','3 styles'),
      'restaurant':(['restaurant','canton'],'Restaurant Website Templates','2 styles'),
      'tutoring':(['education','tutor'],'Tutoring Center Website Templates','2 styles')}
W,H=1920,1080
for k,(v,title,n_label) in SETS.items():
    c=Image.new('RGB',(W,H),(246,242,234)); d=ImageDraw.Draw(c)
    d.text((W//2,120),title,font=ImageFont.truetype(B,80),fill=(28,28,28),anchor='mm')
    d.text((W//2,205),f'{n_label}  ·  English, Chinese & Japanese  ·  one-time purchase',font=ImageFont.truetype(S,38),fill=(95,90,82),anchor='mm')
    n=len(v); gap=40
    w=(W-gap*(n+1))//n if n==3 else 860
    h=int(w*1080/1920); x0=(W-(n*w+(n-1)*gap))//2; y=290+(H-290-h)//2
    for i,s in enumerate(v):
        im=Image.open(f'sales/covers/en/{s}-cover.png').convert('RGB').resize((w,h),Image.LANCZOS)
        x=x0+i*(w+gap); d.rectangle((x-3,y-3,x+w+2,y+h+2),fill=(205,198,186)); c.paste(im,(x,y))
    c.save(f'sales/covers/en/{k}-bundle-cover.png',optimize=True)
    print(k)
