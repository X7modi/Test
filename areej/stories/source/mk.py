STAR='<svg width="22" height="22" viewBox="0 0 22 22"><path d="M11 0 L14 8 L22 11 L14 14 L11 22 L8 14 L0 11 L8 8 Z" fill="#E0B65C"/></svg>'
DIV=f'<div class="div"><i></i>{STAR}<i></i></div>'
def page(inner,bg=True,flip=False):
    deco=('<div class="pat"></div>'+('<div class="glowA" style="left:auto;right:-160px"></div><div class="glowB" style="right:auto;left:-180px"></div>' if flip else '<div class="glowA"></div><div class="glowB"></div>')) if bg else ''
    return f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><link rel="stylesheet" href="brand.css"></head><body><div class="st">{deco}{inner}</div></body></html>'
def arch(w,h,img,pos='50% 50%',extra=''):
    r=w//2
    return f'<div class="archf" style="width:{w}px;height:{h}px;border-radius:{r}px {r}px 40px 40px;{extra}"><img src="img/{img}" style="object-position:{pos};border-radius:{r-14}px {r-14}px 28px 28px"></div>'
S={}
# 2 · birthday themes: two arches
S['story-2-birthday-themes']=page(f'''
<div class="frame"></div>
<img class="logo" src="img/logo.png" style="position:absolute;top:90px;left:400px;width:280px;height:280px">
<div class="col" style="top:390px;gap:14px"><p class="lead">كل بنوتة إلها حكايتها</p><h1 class="h1 g" style="font-size:86px">ثيمات أعياد الميلاد</h1></div>
<div style="position:absolute;top:730px;right:100px">{arch(420,700,'bday-swan.jpg','40% 50%')}</div>
<div style="position:absolute;top:730px;left:100px">{arch(420,700,'bday-butterfly.jpg','55% 50%')}</div>
<div style="position:absolute;top:1400px;right:100px;width:420px;display:flex;justify-content:center"><span class="btn" style="font-size:36px;padding:16px 44px">ثيم البجعة</span></div>
<div style="position:absolute;top:1400px;left:100px;width:420px;display:flex;justify-content:center"><span class="btn" style="font-size:36px;padding:16px 44px">ثيم الفراشات</span></div>
<div class="col" style="top:1580px;gap:30px">{DIV}<p class="sub" style="font-size:40px">اسمها بالنص • بالونات • لوحة مضيئة</p></div>
''')
# 3 · poll: white vs pastel
S['story-3-poll']=page(f'''
<div class="frame"></div>
<img class="logo" src="img/logo.png" style="position:absolute;top:90px;left:410px;width:260px;height:260px">
<div class="col" style="top:360px;gap:14px"><p class="lead">لخطوبتك…</p><h1 class="h1 g" style="font-size:100px">شو بتختاري؟</h1></div>
<div style="position:absolute;top:640px;right:100px;width:420px;height:720px;border:3px solid #CFA24C;border-radius:28px;overflow:hidden"><img src="img/engage-white.jpg" style="width:100%;height:100%;object-fit:cover;object-position:52% 60%"><span class="tag" style="font-size:34px;padding:12px 28px">أبيض كلاسيك</span></div>
<div style="position:absolute;top:640px;left:100px;width:420px;height:720px;border:3px solid #CFA24C;border-radius:28px;overflow:hidden"><img src="img/garden.jpg" style="width:100%;height:100%;object-fit:cover;object-position:45% 50%"><span class="tag" style="font-size:34px;padding:12px 28px">ألوان باستيل</span></div>
<div style="position:absolute;top:960px;left:490px;width:100px;height:100px;border-radius:50%;background:linear-gradient(180deg,#F3D58A,#B8852F);display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:800;color:#5A0B1F;box-shadow:0 10px 30px rgba(0,0,0,.4)">أو</div>
<div class="col" style="top:1440px;gap:26px">{DIV}<p style="font-size:40px;font-weight:600;color:#F1D9A8">صوّتوا هون ↓</p></div>
''',flip=True)
# 4 · engagement white full-bleed photo (like Katb/Detail stories)
S['story-4-engagement']=page(f'''
<div style="position:absolute;inset:0;background:#5A0B1F"></div>
<img src="img/engage-white.jpg" style="position:absolute;top:0;left:0;width:1080px;height:1350px;object-fit:cover;object-position:72% 50%">
<div style="position:absolute;top:0;left:0;right:0;height:360px;background:linear-gradient(180deg,rgba(90,11,31,.85),rgba(90,11,31,0))"></div>
<div style="position:absolute;top:1050px;left:0;right:0;height:310px;background:linear-gradient(180deg,rgba(90,11,31,0),#5A0B1F)"></div>
<div class="frame"></div>
<img class="logo" src="img/logo.png" style="position:absolute;top:60px;left:420px;width:240px;height:240px">
<div class="col" style="top:1340px;gap:22px">
<h1 class="h1 g" style="font-size:104px">خطوبة بالأبيض</h1>
<p class="lead" style="font-size:46px;color:#FFF5E8">هادية… وبتلمع</p>
{DIV}
<p class="sub">ورد أبيض • كرسي الطاووس • لوحة ترحيب مضيئة</p></div>
''',bg=False)
# 5 · booking CTA with three arches
S['story-5-book']=page(f'''
<div class="frame"></div>
<img class="logo" src="img/logo.png" style="position:absolute;top:80px;left:390px;width:300px;height:300px">
<div class="col" style="top:390px;gap:14px"><p class="lead">مناسبتكم الجاية علينا</p><h1 class="h1 g" style="font-size:112px">احجزوا موعدكم</h1></div>
<div style="position:absolute;top:720px;left:0;right:0;display:flex;justify-content:center;gap:26px;align-items:flex-end">
{arch(280,470,'garden.jpg','50% 45%','margin-bottom:40px')}{arch(320,560,'katb.jpg','45% 40%')}{arch(280,470,'bday-swan.jpg','40% 40%','margin-bottom:40px')}</div>
<div class="col" style="top:1360px;gap:34px">{DIV}
<div class="btn">راسلونا ع الخاص</div>
<p style="font-size:40px;font-weight:400;color:#F1D9A8;direction:ltr">@areej.events1</p></div>
''')
for k,v in S.items(): open(k+'.html','w').write(v)
