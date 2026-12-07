# arch helper: width w -> height w*1.0896 (photo aspect 2160x2353)
def arch(cx,top,w,img,label):
    h=round(w*2353/2160)
    return (f'<div class="abs arch" style="left:{cx-w/2}px;top:{top}px;width:{w}px;height:{h}px"><img src="img/{img}.png"></div>'
            f'<div class="abs pill" style="left:{cx}px;top:{top+h-31}px;transform:translateX(-50%)">{label}</div>')
def page(body):
    return ('<!DOCTYPE html><html lang="ar"><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"></head>'
            '<body><div class="poster"></div>'+body+'</body></html>')
def head(kicker,t1,t2,t1y=505,t2y=670):
    return (f'<div class="abs c kicker" style="top:112px">{kicker}</div>'
            f'<div class="abs logo" style="left:325px;top:170px"></div>'
            f'<div class="abs c t1" style="top:{t1y}px">{t1}</div>'
            +(f'<div class="abs c t2" style="top:{t2y}px">{t2}</div>' if t2 else ''))
def foot(cta,y=1640):
    return f'<div class="abs c divider" style="top:{y}px"></div><div class="abs c cta" style="top:{y+42}px">{cta}</div>'
S={}
S['story-2-birthday']=page(head('عيد ميلاد · ثيم الأقحوان','يوم ميلادها','بألوان الربيع')+arch(540,830,640,'birthday','عيد ميلاد')+foot('بدك متله لبنوتك؟ ابعتيلنا 👇'))
S['story-3-poll']=page(head('نفس الغرفة · ستايلين','أي وحدة','بتختاري؟')+arch(795,850,460,'katb','كتب كتاب')+arch(285,850,460,'khetbe','خطوبة')
   +'<div class="abs c divider" style="top:1450px"></div><div class="abs c cta" style="top:1490px">صوّتي هون 👇</div>')
S['story-4-henna-bride']=page(head('ليلة العروس','من الحنّة','لطلعة العروس')+arch(795,850,460,'henna','حِنّة')+arch(285,850,460,'tala','طلعة عروس')+'<div class="abs c kicker" style="top:1455px;font-size:38px;color:#ead2a6">فوانيس وذهب للحنّة · ورد وتول للطلعة</div>'+foot('احجزي ليلتك من هلّق 👇'))
S['story-5-aqiqa']=page(head('أهلا بالمولود الجديد','عقيقة مباركة','بالأخضر والذهبي')+arch(540,830,640,'aqiqa','عقيقة')+foot('شو مناسبتك؟ ابعتيلنا 👇'))
for k,v in S.items(): open(k+'.html','w').write(v)
