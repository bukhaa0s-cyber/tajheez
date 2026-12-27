"""Builds public/index.html (the real app) from the demo page, so both keep the same screens."""
import pathlib,re
root=pathlib.Path(__file__).resolve().parent
s=(root/'demo.html').read_text(encoding='utf-8')
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:100]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
s=re.sub(r'<meta name="claude:search"[^>]*>\n','<link rel="manifest" href="manifest.webmanifest">\n<link rel="apple-touch-icon" href="icon-180.png">\n<meta name="theme-color" content="#ECE9E1">\n<meta name="apple-mobile-web-app-capable" content="yes">\n',s)
R('<main id="app"><div class="top"><h1>تجهيز الشقق اليومية</h1><span class="demo">بيانات تجريبية</span></div></main>','<main id="app"><div class="top"><h1>تجهيز الشقق</h1></div></main>')
cut('const save=()=>{for(;;)','\n','const save=()=>cloud.save();const img=p=>cloud.img(p);')
s=s.replace('src="${p}"','src="${img(p)}"');assert s.count('${img(p)}')>=2
R('<img src="${i.ph}"','<img src="${img(i.ph)}"',s.count('<img src="${i.ph}"'))
R('، بيانات تجريبية</span>','</span>')
R('<h1>تجهيز الشقق اليومية</h1><span class="demo">بيانات تجريبية</span></div>`}','<h1>تجهيز الشقق</h1></div>`}')
i=s.index("${!inn||S.open||S.bell||S.ed||S.role");j=s.index("}</div>",i)+1;s=s[:i]+s[j:]
R(" const m=me(),t=T[m?S.lang:S.f.lang];"," if(cloud.boot)return '<section class=\"panel\"><p class=\"m\" role=\"status\">جاري التحميل…</p></section>';\n const m=me(),t=T[m?S.lang:S.f.lang];")
cut(' <section class="panel" dir="rtl" lang="ar"><div><h2>دخول سريع','`;\n}\n',' ${r?\'\':\'<button class="btn alt" data-a="google">\'+t.gIn+\'</button>\'}')
R("(big?640:400)/i.width","1000/i.width");R("q.toDataURL('image/jpeg',big?.6:.5)","q.toDataURL('image/jpeg',.65)")
R("end=v=>{const[w,a,j]=p.split(':');","end=v=>{const id=u.id,u2=S.units.find(x=>x.id===id);if(u2)u=u2;const[w,a,j]=p.split(':');")
R("const c=e.target.dataset.c,p=e.target.dataset.p,u=cur();if(!u)return;","const c=e.target.dataset.c,p=e.target.dataset.p;let u=cur();if(!u)return;")
R("const text=(n,l)=>n.from===l?","const text=(n,l)=>{const x=cloud.said(n,l);return n.from===l?")
R("n.tr[l]?`<span dir=\"auto\">${esc(n.txt)}</span><span class=\"tl\" dir=\"auto\">${esc(n.tr[l])}","x.t?`<span dir=\"auto\">${esc(n.txt)}</span><span class=\"tl\" dir=\"auto\">${esc(x.t)}")
R("${n.st[l]==='wait'?T[l].trW:`${T[l].trF} <button data-a=\"retry\">${T[l].retry}</button>`}</span>`;","${x.fail?`${T[l].trF} <button data-a=\"retry\">${T[l].retry}</button>`:T[l].trW}</span>`};")
R("const line=(n,l)=>esc(n.from!==l&&n.tr[l]||n.txt)","const line=(n,l)=>esc(n.from!==l&&(n.tr[l]||cloud.said(n,l).t)||n.txt)")
cut("S.log.filter(x=>x.u===u.id).slice(2)","tell('work','nOk'","")
cut(" if(!err&&f==='login'){","\n draw()});"," if(!err)await cloud.submit(f,n,t,p);")
R("${T[l].tapN}</p></section>`}","${T[l].tapN}</p></section>${cloud.canAsk()?`<button class=\"btn\" data-a=\"notif\">${T[l].askN}</button>`:''}${cloud.sound(l)}`}")
R("function draw(){","let lastH='';\nfunction draw(quiet){")
R(" app.innerHTML=`<div class=\"stack\"><div class=\"top\""," const html=`<div class=\"stack\"><div class=\"top\"")
R("${inn&&S.role==='boss'?nav():''}`;\n","${inn&&S.role==='boss'?nav():''}`;\n if(quiet===true&&!moved&&html===lastH)return; // nothing visible changed: leave the page alone\n app.innerHTML=lastH=html;\n")
R("app.addEventListener('change',e=>{","app.addEventListener('click',e=>{if(e.target.type==='file')cloud.picking(e.target,onPick)},true);\nconst onPick=e=>{")
i=s.index("const onPick=");j=s.index("\n});",i);s=s[:j]+"\n};app.addEventListener('change',onPick);"+s[j+4:]
R("${!inn?gate():S.role==='boss'?boss():work()}","${inn&&!S.open&&!S.ed&&!S.bell?cloud.banner(l):''}${!inn?gate():S.role==='boss'?boss():work()}")
i=s.index("const hot=window.claude?.hot;");j=s.index("</script>",i)
s=s[:i]+s[j:]
R('<script>\nconst KEY=','<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-app-compat.js"></script>\n<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-auth-compat.js"></script>\n<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-firestore-compat.js"></script>\n<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-messaging-compat.js"></script>\n<script src="config.js"></script>\n<script>\nconst KEY=')
i=s.rindex('</script>')+9;s=s[:i]+'\n<script src="cloud.js"></script>'+s[i:]
assert 'تجريبي' not in re.sub(r'const seed=.*?new:1}\]}}};','',s,flags=re.S).split('/* data saved')[0],[m.start() for m in re.finditer('تجريبي',s)]
(root.parent/'public/index.html').write_text(s,encoding='utf-8');print('built',len(s))
