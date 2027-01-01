"""Builds public/index.html (the real app) from the demo page, so both keep the same screens."""
import pathlib,re,hashlib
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
R("const SHOT=[640,.5];","const SHOT=[1280,.62];")
s=s.replace('src="${p}"','src="${img(p)}"');assert s.count('${img(p)}')>=2
R('<img src="${i.ph}"','<img src="${img(i.ph)}"',s.count('<img src="${i.ph}"'))
R('، بيانات تجريبية</span>','</span>')
R('<h1>تجهيز الشقق اليومية</h1><span class="demo">بيانات تجريبية</span></div>`}','<h1>تجهيز الشقق</h1></div>`}')
i=s.index("${!inn||S.open||S.bell||S.ed||S.role");j=s.index("}</div>",i)+1;s=s[:i]+s[j:]
R(" const m=me(),t=T[m?S.lang:S.f.lang];"," if(cloud.boot)return '<section class=\"panel\"><p class=\"m\" role=\"status\">جاري التحميل…</p></section>';\n const m=me(),t=T[m?S.lang:S.f.lang];")
cut(' <section class="panel" dir="rtl" lang="ar"><div><h2>دخول سريع','`;\n','<button class="btn alt" data-a="google">${T[S.f.lang].gIn}</button>')
R("const c=inv8();x.inv=Date.now()+DAY1;x.seen=0;INV[c]=x.id;return c},","return cloud.makeInv(x)},")
R("useInv=async c=>{const x=user(INV[c]);if(!x||x.seen||x.inv<Date.now())return'iBad';delete INV[c];enter(x);tell('boss','in',null,x.name);return''};","useInv=c=>cloud.useInv(c);")
R("const x={id:Date.now(),r:'work',name:n,tel:'',st:'on',lang,seen:0},c=await makeInv(x);S.users.push(x);S.f.name='';","let x={id:null,r:'work',name:n.slice(0,60),tel:'',st:'on',lang,seen:0,bell:0},c;try{c=await makeInv(x)}catch(e){err='eNet';return}S.f.name='';x.id=x.nid;")
R("const text=(n,l)=>n.v?vox(n,l):n.from===l?","const text=(n,l)=>{if(n.v)return vox(n,l);const x=cloud.said(n,l);return n.from===l?")
R("(n.txt?text({...n,v:null},l):'');","(n.txt?text({...n,v:null},l):cloud.vox(n,l));")
R("n.from===l?n.txt:n.tr[l]||'';","n.txt?n.from===l?n.txt:cloud.said(n,l).t||'':cloud.heard(n,l).t||'';")
R("const heard=n=>'';","const heard=n=>n.v?cloud.heard(n,'ar').o||'':'';")
R("const fullA=async v=>v;","const fullA=v=>cloud.full(v);")
R("n.tr[l]?`<span dir=\"auto\">${esc(n.txt)}</span><span class=\"tl\" dir=\"auto\">${esc(n.tr[l])}","x.t?`<span dir=\"auto\">${esc(n.txt)}</span><span class=\"tl\" dir=\"auto\">${esc(x.t)}")
R("${n.st[l]==='wait'?T[l].trW:`${T[l].trF} <button data-a=\"retry\">${T[l].retry}</button>`}</span>`;","${x.fail?`${T[l].trF} <button data-a=\"retry\">${T[l].retry}</button>`:T[l].trW}</span>`};")
R("const line=(n,l)=>esc(n.from!==l&&n.tr[l]||n.txt)","const line=(n,l)=>esc(n.from!==l&&(n.tr[l]||cloud.said(n,l).t)||n.txt)")
cut("S.log.filter(x=>x.u===u.id).slice(2)","tell('work','nOk'","")
cut(" if(!err&&f==='login'){","\n draw()});"," if(!err)await cloud.submit(f,n,t,p);")
R("${T[l].tapN}</p></section>`}","${T[l].tapN}</p></section>${cloud.canAsk()?`<button class=\"btn\" data-a=\"notif\">${T[l].askN}</button>`:''}${cloud.sound(l)}`}")
R("const full=async p=>typeof p==='string'?p:null;","const full=p=>typeof p==='string'?cloud.full(p):null;")
R("const said2=n=>n.from==='ar'?'':n.tr?.ar||'';","const said2=n=>n.from==='ar'?'':(n.txt?cloud.said(n,'ar').t:cloud.heard(n,'ar').t)||'';")
R("const bkPanel=()=>'';","const bkPanel=()=>cloud.bkPanel();")
R("return S.log.filter(x=>x.ok>=a&&x.ok<b)};","return cloud.month(a,b)};")
R("function draw(){","let lastH='';\nfunction draw(quiet){")
R(" app.innerHTML=`<div class=\"stack\"><div class=\"top\""," const html=`<div class=\"stack\"><div class=\"top\"")
R("${inn&&S.role==='boss'&&!S.gv?nav():''}`;\n","${inn&&S.role==='boss'&&!S.gv?nav():''}`;\n if(quiet===true&&!moved&&html===lastH)return; // nothing visible changed: leave the page alone\n app.innerHTML=lastH=html;\n")
R("${!inn?gate():S.role==='boss'?boss():work()}","${inn?cloud.net(l):''}${inn&&!S.open&&!S.ed&&!S.bell&&!gOn()&&(S.role!=='boss'||S.tab==='units')?cloud.banner(l):''}${!inn?gate():S.role==='boss'?boss():work()}")
i=s.index("const hot=window.claude?.hot;");j=s.index("</script>",i)
s=s[:i]+s[j:]
R('<script>\nconst KEY=','<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-app-compat.js"></script>\n<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-auth-compat.js"></script>\n<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-firestore-compat.js"></script>\n<script src="https://www.gstatic.com/firebasejs/10.14.1/firebase-messaging-compat.js"></script>\n<script src="config.js"></script>\n<script>\nconst KEY=')
i=s.rindex('</script>')+9;s=s[:i]+'\n<script src="cloud.js?v='+hashlib.sha256((root.parent/'public/cloud.js').read_bytes()).hexdigest()[:10]+'"></script>'+s[i:]
assert 'تجريبي' not in re.sub(r'const seed=.*?new:1}\]}}};','',s,flags=re.S).split('/* data saved')[0],[m.start() for m in re.finditer('تجريبي',s)]
(root.parent/'public/index.html').write_text(s,encoding='utf-8');print('built',len(s))
