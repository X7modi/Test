import os
S=os.path.dirname(os.path.abspath(__file__))
P=[
dict(n=1,dark=1,tag="من نحن",acc="#FF4F2B",h='كل تصميم<br>بيبلش بـ<em>نقطة حبر</em>',s='استوديو تصميم أونلاين من فلسطين<br>مطبوعات · سوشيال ميديا · عروض تقديمية',cta='اطلب تصميمك من الرابط بالبايو'),
dict(n=2,dark=1,tag="مطبوعات",acc="#6B7BFF",h='كرتك هو<br><em>أول انطباع</em>',s='كرت شخصي فخم وجاهز للمطبعة من أول مرة<br>CMYK · هوامش قص · نسخة للواتساب',chip='يبدأ من ٥٠₪'),
dict(n=3,dark=0,tag="سوشيال",acc="#FF4F2B",h='٣ غلطات بتخلي<br>صفحتك <em>تبيّن رخيصة</em>',list=['ألوان كثيرة بدون هوية','خط مختلف بكل بوست','صور مشوّشة وجودة واطية'],cta='صفحتك علينا ← الرابط بالبايو'),
dict(n=4,dark=1,tag="عروض تقديمية",acc="#6B7BFF",h='شريحة وحدة<br>ممكن <em>تخسّرك العلامة</em>',s='نص مزحوم، ألوان عشوائية، وخط صغير<br>انت جيب المحتوى، واحنا منخليه يجنن'),
dict(n=5,dark=0,tag="كيف تطلب",acc="#FF4F2B",h='اطلب تصميمك<br>بـ<em>٥ خطوات</em>',steps=['ابعت فكرتك','السعر والمدة','مسودة أولى','تعديلين مجانًا','استلم ملفك']),
dict(n=6,dark=1,tag="مطبوعات",acc="#6B7BFF",h='شو يعني ملف<br><em>جاهز للطباعة؟</em>',s='عشان اللون اللي بتشوفه عالشاشة<br>يطلع هو نفسه عالورق',chips=['CMYK','Bleed ٣ ملم','300 DPI']),
dict(n=7,dark=0,tag="سوشيال",acc="#FF4F2B",h='هوية مطعمك<br><em>بتفتح النفس؟</em>',s='منيو، كاسات، علب، وبوستات<br>هوية وحدة لكل اشي بيوصل لإيد الزبون'),
dict(n=8,dark=1,tag="باكج الطالب",acc="#6B7BFF",h='عرض تخرّجك<br><em>يستاهل يكون أحلى</em>',s='بريزنتيشن لحد ١٥ شريحة + بوستر',chip='١٠٠₪ بس'),
dict(n=9,dark=0,tag="عرض الافتتاح",acc="#FF4F2B",h='خصم <em>٢٠٪</em><br>لأول ١٠ زبائن',s='على كل خدمات حبر، لحد ما تخلص الأماكن',cta='احجز مكانك: رسالة عالخاص'),
]
AR='٠١٢٣٤٥٦٧٨٩'
def ar(n): return AR[n]+' / '+AR[9]
css=''.join(f"@font-face{{font-family:T;src:url(fonts/{w}.otf);font-weight:{n}}}" for w,n in [('Light',300),('Regular',400),('Medium',500),('Bold',700),('Black',900)])
for p in P:
    d=p['dark']; fg='#F6F4EF' if d else '#12131A'; soft='rgba(246,244,239,.72)' if d else '#55545C'
    line='rgba(246,244,239,.22)' if d else 'rgba(18,19,26,.16)'
    acc=p['acc']; tagbg=acc if not d or acc=='#FF4F2B' else '#3346FF'
    em = acc if d else ('#FF4F2B')
    logo='hibr-ar-paper.svg' if d else 'hibr-ar-ink.svg'
    shade='linear-gradient(180deg,rgba(18,19,26,.55) 0%,rgba(18,19,26,0) 45%),linear-gradient(0deg,rgba(18,19,26,.75) 0%,rgba(18,19,26,0) 22%)' if d else 'linear-gradient(0deg,rgba(246,244,239,.85) 0%,rgba(246,244,239,0) 18%)'
    extra=''
    if p.get('list'):
        extra='<ol class=ls>'+''.join(f'<li><b>{AR[i+1]}</b>{t}</li>' for i,t in enumerate(p['list']))+'</ol>'
    if p.get('steps'):
        extra='<div class=st>'+''.join(f'<div><b>{AR[i+1]}</b><span>{t}</span></div>' for i,t in enumerate(p['steps']))+'</div>'
    if p.get('chips'):
        extra='<div class=cs>'+''.join(f'<span>{t}</span>' for t in p['chips'])+'</div>'
    sub=f'<p class=s>{p["s"]}</p>' if p.get('s') else ''
    chip=f'<div class=price>{p["chip"]}</div>' if p.get('chip') else ''
    foot=p.get('cta','hibr.studio@')
    html=f'''<!doctype html><html lang=ar dir=rtl><meta charset=utf-8><style>{css}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:T;color:{fg};background:{'#12131A' if d else '#F6F4EF'}}}
.bg{{position:absolute;inset:0;background:{shade},url(img/{p['n']}.png) center bottom/cover}}
.w{{position:absolute;inset:0;padding:64px 72px 56px;display:flex;flex-direction:column}}
.top{{display:flex;align-items:center;justify-content:space-between;padding-bottom:26px;border-bottom:1.5px solid {line}}}
.top img{{height:50px}}
.tag{{font-weight:700;font-size:25px;padding:9px 22px 11px;border-radius:999px;background:{tagbg};color:#F6F4EF;letter-spacing:0}}
.no{{font-weight:500;font-size:24px;color:{soft};margin-inline-start:18px}}
.tr{{display:flex;align-items:center}}
h1{{font-weight:900;font-size:104px;line-height:1.16;margin-top:54px;letter-spacing:-.5px}}
h1 em{{font-style:normal;color:{em}}}
.s{{font-weight:400;font-size:33px;line-height:1.55;color:{soft};margin-top:22px}}
.price{{align-self:flex-start;margin-top:26px;font-weight:700;font-size:30px;padding:10px 26px 13px;border:2px solid {fg};border-radius:999px}}
.ls{{list-style:none;margin-top:26px}}
.ls li{{font-size:34px;font-weight:500;line-height:1.3;display:flex;align-items:center;gap:18px;margin-bottom:12px}}
.ls b{{width:50px;height:50px;border-radius:50%;background:#12131A;color:#F6F4EF;display:grid;place-items:center;font-size:28px;font-weight:700}}
.st{{display:flex;gap:12px;margin-top:30px}}
.st div{{flex:1;border-top:3px solid #12131A;padding-top:12px}}
.st b{{display:block;font-size:44px;font-weight:900;color:#FF4F2B;line-height:1}}
.st span{{display:block;font-size:28px;font-weight:500;margin-top:8px;line-height:1.3}}
.cs{{display:flex;gap:14px;margin-top:28px}}
.cs span{{font-size:29px;font-weight:700;padding:10px 24px 12px;border-radius:14px;background:rgba(246,244,239,.1);border:1.5px solid rgba(246,244,239,.3);direction:ltr}}
.ft{{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:27px;font-weight:500}}
.ft .h{{direction:ltr;font-weight:700}}
.dot{{display:inline-block;width:13px;height:13px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#FF4F2B;margin-inline-end:12px}}
</style><body><div class=bg></div><div class=w>
<div class=top><img src={logo}><div class=tr><span class=tag>{p['tag']}</span><span class=no>{ar(p['n'])}</span></div></div>
<h1>{p['h']}</h1>{sub}{extra}{chip}
<div class=ft><span><i class=dot></i>{foot}</span><span class=h>@hibr.studio</span></div>
</div></body></html>'''
    if foot=='hibr.studio@': html=html.replace(f'<i class=dot></i>{foot}','<i class=dot></i>صمّم واطبع بدون وجع راس')
    open(f"{S}/p{p['n']}.html",'w').write(html)
