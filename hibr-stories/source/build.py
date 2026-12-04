import os
from PIL import Image
S=os.path.dirname(os.path.abspath(__file__))
def topcol(n):
    im=Image.open(f'{S}/img/{n}.png').convert('RGB'); w,h=im.size
    px=[im.getpixel((x,4)) for x in range(0,w,16)]
    return '#%02x%02x%02x'%tuple(sum(c[i] for c in px)//len(px) for i in range(3))
P=[
dict(n=1,img=1,dark=1,h='صار عنا<br><em>صفحة!</em>',s='حبر، استوديو تصميم أونلاين من فلسطين<br>تابعنا عشان ما يفوتك عرض الافتتاح'),
dict(n=2,img=5,dark=0,h='بدك تصميم؟<br><em>ابعتلنا</em>',s='اضغط عالرابط تحت، ومنرد عليك بأسرع وقت',sticker='link'),
dict(n=3,img=3,dark=0,h='صفحتك<br><em>مرتبة؟</em>',s='صوّت بصراحة، ما حدا رح يعرف',sticker='poll'),
dict(n=4,img=2,dark=1,h='أسعارنا',s='بالشيكل، وبدون مفاجآت',prices=[('بوست سوشيال','٣٠₪'),('ستوري','١٥₪'),('كرت شخصي أو فلاير','٥٠₪'),('دعوة عرس أو تخرج','٦٠₪'),('منيو','١٠٠–١٥٠₪'),('لوجو','١٥٠–٢٥٠₪'),('بريزنتيشن (١٠ شرايح)','٦٠₪')]),
dict(n=5,img=9,dark=0,h='خصم <em>٢٠٪</em><br>لأول ١٠ زباين',s='الأماكن محدودة، احجز قبل ما تخلص',sticker='countdown'),
dict(n=6,img=8,dark=1,h='باكج الطالب<br><em>١٠٠₪ بس</em>',s='بريزنتيشن لحد ١٥ شريحة + بوستر<br>ابعتلنا موعد مناقشتك عالخاص'),
dict(n=7,img=6,dark=1,h='اسألنا<br><em>أي اشي</em>',s='عن التصميم والطباعة، ومنجاوب بالستوري',sticker='question'),
dict(n=8,img=7,dark=0,h='عندك مطعم<br>أو <em>كافيه؟</em>',s='منيو، ستيكر، كاسات، وبوستات<br>هوية وحدة لكل اشي، ابعتلنا عالخاص'),
]
css=''.join(f"@font-face{{font-family:T;src:url(fonts/{w}.otf);font-weight:{n}}}" for w,n in [('Light',300),('Regular',400),('Medium',500),('Bold',700),('Black',900)])
for p in P:
    d=p['dark']; fg='#F6F4EF' if d else '#12131A'; soft='rgba(246,244,239,.72)' if d else '#55545C'
    em='#6B7BFF' if d and p['n'] in (4,6,7) else '#FF4F2B'
    tc=topcol(p['img']); logo='hibr-ar-paper.svg' if d else 'hibr-ar-ink.svg'
    imgtop = 1920-1350 + (180 if p.get('prices') else 0)
    rows=''
    if p.get('prices'):
        rows='<div class=pr>'+''.join(f'<div><span>{a}</span><i></i><b>{b}</b></div>' for a,b in p['prices'])+'</div>'
    html=f'''<!doctype html><html lang=ar dir=rtl><meta charset=utf-8><style>{css}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;font-family:T;color:{fg};background:{tc}}}
.im{{position:absolute;left:0;top:{imgtop}px;width:1080px;height:1350px;background:url(img/{p['img']}.png) center/cover}}
.im:after{{content:"";position:absolute;inset:0;background:linear-gradient(180deg,{tc} 0%,{tc}00 22%)}}
.w{{position:absolute;inset:0;padding:230px 84px 0;display:flex;flex-direction:column;align-items:center;text-align:center}}
.w>img{{height:62px}}
h1{{font-weight:900;font-size:{120 if not p.get('prices') else 130}px;line-height:1.14;margin-top:70px}}
h1 em{{font-style:normal;color:{em}}}
.s{{font-size:36px;line-height:1.55;color:{soft};margin-top:26px}}
.pr{{width:100%;margin-top:44px;text-align:right}}
.pr div{{display:flex;align-items:baseline;gap:16px;font-size:38px;padding:15px 0}}
.pr span{{font-weight:500}} .pr b{{font-weight:900;color:#F6F4EF}}
.pr i{{flex:1;border-bottom:2px dotted rgba(246,244,239,.3);transform:translateY(-8px)}}
.ft{{position:absolute;left:0;right:0;bottom:240px;text-align:center;font-size:30px;font-weight:700;direction:ltr;color:{fg}}}
.dot{{display:inline-block;width:14px;height:14px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#FF4F2B;margin-right:14px}}
</style><body><div class=im></div><div class=w><img src={logo}><h1>{p['h']}</h1><p class=s>{p['s']}</p>{rows}</div>
</body></html>'''
    open(f"{S}/s{p['n']}.html",'w').write(html)
