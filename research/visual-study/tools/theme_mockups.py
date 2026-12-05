from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
A=ImageFont.truetype('fonts/Anton.ttf',78); S=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',20)
N=ImageFont.truetype('fonts/Anton.ttf',96); L=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',30)
def hexc(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def mock(name,bg_edge,bg_mid,acc,glow,out):
    W,H=1280,720
    y,x=np.mgrid[0:H,0:W]; r=np.sqrt(((x-W/2)/W)**2+((y-H/2)/H)**2)/0.7; r=np.clip(r,0,1)[...,None]
    e=np.array(hexc(bg_edge)); m=np.array(hexc(bg_mid)); img=(m*(1-r)+e*r)
    img+=np.random.normal(0,3,img.shape)  # grain
    base=Image.fromarray(np.clip(img,0,255).astype('uint8'))
    # spotlight cone tinted
    cone=Image.new('L',(W,H),0); d=ImageDraw.Draw(cone); d.polygon([(390,0),(470,0),(560,560),(300,560)],fill=70); cone=cone.filter(ImageFilter.GaussianBlur(25))
    base=Image.composite(Image.new('RGB',(W,H),tuple(int(c*0.5+120) for c in hexc(acc))),base,cone)
    d=ImageDraw.Draw(base)
    # floor
    for xx in range(60,W-60,24): d.line([(xx,560),(xx+12,560)],fill=(90,90,90),width=2)
    # glow layer
    gl=Image.new('RGB',(W,H),(0,0,0)); g=ImageDraw.Draw(gl)
    # you figure
    g.ellipse([400,400,460,460],fill=hexc(glow)); g.rounded_rectangle([385,465,475,560],30,fill=hexc(glow))
    # caption
    t1="YOU'VE BEEN BROKE FOR"; t2="TWO YEARS."
    w1=d.textlength(t1,font=A); w2=d.textlength(t2,font=A)
    tx=(W-(w1+20+w2))/2
    g.text((tx+w1+20,40),t2,font=A,fill=hexc(acc))
    # counter
    g.text((800,300),"$48,210",font=N,fill=hexc(acc))
    blur=gl.filter(ImageFilter.GaussianBlur(14))
    base=Image.fromarray(np.clip(np.array(base).astype(int)+np.array(blur).astype(int)*0.9,0,255).astype('uint8'))
    d=ImageDraw.Draw(base)
    d.ellipse([400,400,460,460],fill=(242,242,242)); d.rounded_rectangle([385,465,475,560],30,fill=(242,242,242))
    for i,xx in enumerate([180,260]):  # grey crowd
        d.ellipse([xx,420,xx+44,464],fill=(85,85,85)); d.rounded_rectangle([xx-10,468,xx+54,560],24,fill=(85,85,85))
    d.text((tx,40),t1,font=A,fill=(242,242,242)); d.text((tx+w1+20,40),t2,font=A,fill=hexc(acc))
    d.text((800,300),"$48,210",font=N,fill=hexc(acc)); d.text((806,280),"N E T   W O R T H   A T   3 5",font=S,fill=(160,160,160))
    # pill tag
    d.rounded_rectangle([388,580,472,612],16,outline=hexc(acc),width=2); d.text((412,584),"YOU",font=S,fill=hexc(acc))
    # label band
    d.rectangle([0,H-60,W,H],fill=(0,0,0)); d.text((24,H-48),name,font=L,fill=hexc(acc))
    base.save(out,quality=88)
themes=[("1  EMERALD GREEN  #2BD97C  (money)","#070A08","#121A15","#2BD97C","#2BD97C","t1.jpg"),
("2  ELECTRIC BLUE on navy  #3AA0FF","#060A14","#101A2E","#3AA0FF","#3AA0FF","t2.jpg"),
("3  VIOLET  #A259FF","#09070D","#16121F","#A259FF","#A259FF","t3.jpg"),
("4  EMBER ORANGE  #FF6A1A","#0B0806","#1A130F","#FF6A1A","#FF6A1A","t4.jpg")]
for t in themes: mock(*t)
m=Image.new('RGB',(2560,1440))
for i,t in enumerate(themes): m.paste(Image.open(t[5]),((i%2)*1280,(i//2)*720))
m.save('theme-options.jpg',quality=85)
