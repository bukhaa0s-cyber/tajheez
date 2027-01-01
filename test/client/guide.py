"""The personal link and the step-by-step guide behind it: iPhone (three Safari versions), the app on the iPhone home screen, Android, used and expired links, a new phone, denied permissions, five languages."""
import re,pathlib,time
here=pathlib.Path(__file__).resolve().parent;src=(here/'walk.py').read_text()
i=src.index("  o,s,w,x=[go(dev())");head=src[:i].replace("pathlib.Path(__file__).resolve().parents[2]","here.parents[1]").replace("pathlib.Path(__file__).parent","here")
IP='Mozilla/5.0 (iPhone; CPU iPhone OS 18_7 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/%s Mobile/15E148 Safari/604.1';AN='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Mobile Safari/537.36'
body='''
  def phone(ua,app=0,extra='',url='',c=None):
    if not c:
      c=b.new_context(viewport={'width':390,'height':780},service_workers='block',user_agent=ua,has_touch=True,is_mobile=True,permissions=['clipboard-read','clipboard-write','camera','microphone'])
      c.add_init_script("window.Notification=class{static get permission(){return localStorage.np||'default'}static async requestPermission(){return localStorage.np=localStorage.say||'granted'}};if("+str(app)+"||localStorage.app)Object.defineProperty(navigator,'standalone',{get:()=>true});"+extra)
    p=c.new_page();p.set_default_timeout(5000);p.on('pageerror',lambda e:log.append(str(e)));p.on('console',lambda m:m.type=='error' and 'Failed to load' not in m.text and log.append(m.text))
    p.expose_binding('__send',send);p.expose_binding('__auth',auth)
    p.route('https://www.gstatic.com/**',lambda r:r.fulfill(content_type='text/javascript',body=(here/'fake-firebase.js').read_text() if 'app-compat' in r.request.url else ''))
    p.route('**/config.js',lambda r:r.fulfill(content_type='text/javascript',body="const FIREBASE_CONFIG={apiKey:'t',projectId:'t'},VAPID_KEY='',PUSH_URL='',OWNER_EMAIL='o@x';"));p.route('https://fonts.*/**',lambda r:r.abort())
    pages.append(p);p.goto(URL+url,wait_until='domcontentloaded');p.wait_for_timeout(250);p.evaluate('d=>__push(d)',DB);pump(1);return p
  T=lambda p:p.inner_text('#app');step=lambda p:p.evaluate("gOn()?gAt()+(gAt()==='how'?G.i||0:''):''");nx=lambda p:p.click('#g-gN')
  o=go(dev());o.click('[data-a=google]');pump(3)
  def tab(p,k):
    p.click('.nav [data-v=%s]'%(k if k in('units','flats','more') else 'more'))
    if k not in('units','flats','more'):p.click(f'.rows [data-v={k}]')
  def invite(name,lang):
    if o.locator('#addsup').count()==0:tab(o,'team');o.click('[data-a=nf]')
    o.fill('#fname',name);o.click('#a-'+lang);o.click('#addsup button.btn');pump(4);m=o.evaluate('shown.msg');c=re.search(r'#i=([0-9]{8})&l='+lang,m)[1];assert c[:4]+' '+c[4:] in m and name in m,m
    assert o.get_attribute('a[href^="https://wa.me/"]','href').count(c)==1 and o.locator('#addsup').count()==0;return c,m,next(k[6:] for k,v in DB.items() if k.startswith('users/') and v['name']==name and v['st']=='on')
  # the supervisor writes only a name and a language, and sends the link
  c1,m1,W1=invite('Meharb','bn');U=DB['users/'+W1];assert U['seen']==0 and U['tel']=='' and U['lang']=='bn' and 23.9*36e5<U['inv']-time.time()*1000<24.1*36e5 and 'دعوته صالحة لين' in T(o)
  # iPhone: opening the link uses nothing up; the pictures follow the Safari on the phone; the code is ready for the added app
  for v,key,mark in[('27.0','gA27',0),('26.1','gA26','•••'),('18.5','gA18',0)]:
    p=phone(IP%v,url=f'#i={c1}&l=bn');assert step(p)=='hi' and p.locator('#fpin').count()==0;nx(p);assert step(p)=='add' and p.evaluate("k=>T.bn[k]",key) in T(p),v
    assert c1[:4]+' '+c1[4:] in T(p) and (not mark or mark in p.inner_text('.br')) and ('Open as Web App' in T(p))==(v!='18.5') and ('View More' in T(p))==(v!='18.5');assert c1+'.bn' in p.evaluate('document.cookie');p.screenshot(path=out/f'gd-ios{v[:2]}.png',full_page=True)
    p.click('[data-a=copyC]');assert p.evaluate('navigator.clipboard.readText()')==c1;p.close();pages.remove(p)
  assert DB['users/'+W1]['seen']==0
  # the app opened from its icon: the phone copied the cookie, so the language and the code are already there
  p=phone(IP%'27.0',1,f"document.cookie='tajheez_i={c1}.bn;path=/'");assert step(p)=='in' and p.locator('#icode').count()==0 and p.evaluate('S.f.lang')=='bn'
  p.click('#g-codeGo');pump(4);assert DB['users/'+W1]['seen']>0 and step(p)=='bell',step(p);old=AU['i%s.inv@t.firebaseapp.com'%c1][0];assert old!=c1+'#inv' and len(old)>30,'the link must be used up';assert 'tajheez_i' not in p.evaluate('document.cookie') and not p.evaluate("localStorage['tajheez-burn']||G.c")
  assert [v['n'] for k,v in DB.items() if k.startswith('inbox/boss/') and v['k']=='in']==['Meharb'];o.click('[data-a=bell]');pump();assert 'دخل التطبيق لأول مرة' in T(o);o.click('.nt');assert o.inner_text('h1')=='الفريق' and 'آخر دخول' in T(o)
  # notices: refused first, then how to turn them on, then on
  p.evaluate("localStorage.say='denied'");p.click('#g-gBell');pump(1);assert p.evaluate('T.bn.gBi') in T(p);p.evaluate("localStorage.np='default';localStorage.say='granted'");p.click('#g-gBell');pump(1);assert p.evaluate('T.bn.gB1') in T(p)
  p.click('#g-gNf');assert p.evaluate('T.bn.gBi') in T(p);p.click('#g-gBell');pump(1)
  # the test notice itself was tapped: that is the answer
  p.evaluate("caches.open('tap').then(k=>k.put('tap',new Response(JSON.stringify({title:'x',body:'',id:'try',at:Date.now()})))).then(()=>document.dispatchEvent(new Event('visibilitychange',{bubbles:true})))");p.wait_for_timeout(1300);assert step(p)=='cam' and not p.evaluate('S.bell'),step(p)
  p.click('#p-try');p.wait_for_selector('.shot:not([disabled])');p.click('#shot');p.wait_for_timeout(100);p.click('.cok');assert p.locator('img.pic').count()==1 and step(p)=='cam';nx(p)
  p.click('#mic-try');p.wait_for_selector('#rec.on');p.wait_for_timeout(1200);p.click('#rec .ok');p.wait_for_selector('.aud');nx(p)
  for i in range(8):assert step(p)=='how%d'%i;nx(p)
  p.click('[data-a=gB]');assert step(p)=='how7';nx(p);assert step(p)=='end';n=len(DB);p.click('#g-gEnd');pump();assert step(p)=='' and p.locator('#mine').count()==1;assert not any(k.startswith('photos/') for k in DB),'tries are never sent'
  go(p);pump(3);assert step(p)=='' and p.locator('#mine').count()==1;p.click('[data-a=sets] >> nth=0');p.click('[data-a=gAgain]');assert step(p)=='hi' and 'Meharb' in T(p);p.click('[data-a=gOff]');assert step(p)=='' and p.locator('#mine').count()==1
  # the same link on another phone: refused, and it says what to do
  q=phone(AN,url=f'#i={c1}&l=bn');nx(q);nx(q);q.click('#g-codeGo');pump(2);assert q.evaluate('T.bn.iBad') in T(q) and q.locator('#icode').count()==1 and q.evaluate('location.hash')=='' and not q.evaluate('G.c')
  # a code pasted with its whole message, or written with Bengali numbers
  c2,m2,W2=invite('Rafiq','bn');q.evaluate('m=>navigator.clipboard.writeText(m)',m2);q.click('[data-a=pasteC]');q.wait_for_timeout(200);assert q.input_value('#icode')==c2
  q.fill('#icode',''.join(chr(0x9E6+int(d)) for d in c2));q.click('#g-codeGo');pump(4);assert step(q)=='bell' and DB['users/'+W2]['seen']>0
  # Android: the phone's own install question behind one button; the app then goes on where the page stopped
  c3,m3,W3=invite('Omran','ur');a=phone(AN,url=f'#i={c3}&l=ur');nx(a);assert a.evaluate('T.ur.gM1') in T(a) and 'Install and create shortcut' in T(a)
  a.evaluate("()=>{const e=new Event('beforeinstallprompt');e.prompt=()=>{window.asked=1};e.userChoice=Promise.resolve({outcome:'accepted'});dispatchEvent(e)}");a.click('#g-gInst');a.wait_for_timeout(150);assert a.evaluate('asked')==1 and a.evaluate('T.ur.gIok') in T(a)
  a.evaluate("localStorage.app=1");a2=phone(AN,c=a.context);assert step(a2)=='in' and a2.evaluate('S.f.lang')=='ur';a2.click('#g-codeGo');pump(4);assert step(a2)=='bell' and DB['users/'+W3]['seen']>0;a.close();pages.remove(a)
  # without the camera permission the guide says how to allow it, and the phone's own camera still works
  a2.evaluate("localStorage.np='granted'");a2.evaluate('draw()');assert a2.evaluate('T.ur.gB1') not in T(a2),'no test was sent yet';a2.click('#g-gBell');pump(1);assert a2.evaluate('T.ur.gB1') in T(a2);nx(a2);a2.evaluate("navigator.mediaDevices.getUserMedia=()=>Promise.reject(new Error('no'));0");a2.click('#p-try');a2.wait_for_selector('#camf');a2.click('#camx');assert a2.evaluate("T.ur.gF.replace('{p}','Camera')") in T(a2);a2.click('#p-try');a2.set_input_files('#camf',P);a2.wait_for_timeout(200);a2.click('.cok');assert a2.locator('img.pic').count()==1;log[:]=[x for x in log if 'mic' not in x]
  # a link that was not opened in time
  c4,m4,W4=invite('Late','en');DB['users/'+W4]['inv']=int(time.time()*1000)-1000;pump(2);l=phone(AN,url=f'#i={c4}&l=en');nx(l);nx(l);l.click('#g-codeGo');pump(4);assert l.evaluate('T.en.iBad') in T(l) and DB['users/'+W4]['seen']==0 and l.evaluate('S.me')==None,T(l);assert 'موقوف' in T(o) or DB['users/'+W4]['st']=='off'
  # somebody who signed in another way sees the guide once; a task that is running comes first
  now=int(time.time()*1000);DB['users/W5']={'r':'work','name':'Old','tel':'w5@gmail.com','st':'on','lang':'en','seen':now,'bell':0}
  e=phone(AN);e.evaluate("window.__g={uid:'W5',email:'w5@gmail.com',name:'R'}");e.click('[data-a=google]');pump(3);assert step(e)=='hi'
  sp=[{'id':'s1','type':'bed','name':None,'off':[],'more':[],'things':[]}]
  DB['units/1']={'kind':'turn','gone':1,'bk':None,'nd':None,'dmg':None,'rep':[],'back':0,'late':[],'spent':0,'ins':{},'rpt':{'t':now,'bad':0},'done':[],'ph':{},'sup':{},'scent':None,'chat':[],'redo':None,'t0':now,'t1':0,'id':1,'name':'Waha Grand','next':'','st':'doing','spaces':sp,'team':['W5'],'who':'W5','see':['W5'],'q':None,'co':'12:00','ci':'16:00','ack':now,'sent':now,'lack':{},'up':'','dmk':[],'alt':None};pump(2);assert step(e)=='' and e.locator('[data-a=begin]').count()==1;DB['units/1']['st']='dirty';pump(2);assert step(e)=='hi'
  for _ in range(3):e.click('[data-a=gOff]');assert step(e)=='';go(e);pump(3)
  assert step(e)=='','asked too often'
  # a new link for somebody who already works: it asks first; his task, unit and account follow; the old login closes; the same phone goes on with the new link
  if o.locator('#addsup').count()==0 and o.inner_text('h1')!='الفريق':tab(o,'team')
  o.click('[data-a=ask][data-v="inv:W5"]');assert 'جواله الحالي يطلع' in T(o) and DB['users/W5']['st']=='on';o.click('[data-a=inv][data-v=W5]');pump(4);c5=re.search(r'#i=([0-9]{8})',o.evaluate('shown.msg'))[1];N=DB['users/W5']['moved'];assert DB['users/W5']['st']=='off' and DB['units/1']['who']==N and DB['units/1']['team']==[N] and DB['units/1']['see']==[N] and DB['users/'+N]['tel']=='w5@gmail.com'
  assert e.locator('[data-a=exit]').count()==1 and 'Waha' not in T(e);e.goto('about:blank');e.goto(URL+f'#i={c5}&l=en',wait_until='domcontentloaded');e.wait_for_timeout(250);e.evaluate('d=>__push(d)',DB);pump(4);assert step(e)=='hi' and e.evaluate('S.me')==None,T(e);nx(e);nx(e);e.click('#g-codeGo');pump(4);assert e.evaluate('S.me')==N and DB['users/'+N]['seen']>0
  # the supervisor looks at the guide himself: both phones, nothing is saved
  k=len(DB);tab(o,'team');o.click('[data-a=nf]');o.click('#a-am');o.click('[data-a=gView]');assert step(o)=='hi' and o.locator('.nav').count()==0;nx(o);assert 'Add to Home Screen' in T(o);o.click('[data-a=gd][data-v=a]');assert 'Install' in T(o)
  seen=0
  while o.locator('#g-gEnd').count()==0:
    (o.click('[data-a=gN]') if o.locator('#g-gN').count()==0 else nx(o));seen+=1;assert seen<20
  o.click('#g-gEnd');assert o.inner_text('h1')=='الفريق' and len(DB)==k and o.evaluate('S.f.lang')=='ar'
  # every language, every page, both phones: nothing missing, nothing too wide, and the speaker has words
  for l in('ar','en','ur','bn','am'):
    for g in('i','a'):
      o.evaluate("([l,g])=>{act.gView();S.f.lang=l;S.gd=g;draw()}",[l,g]);n=0
      while 1:
        t=T(o);assert 'undefined' not in t and '{' not in t,(l,g,step(o),t);assert o.evaluate('document.documentElement.scrollWidth')<=390,(l,g,step(o));assert o.evaluate("[...document.querySelectorAll('.fbar .btn,.mk span,.chips button,.mini *')].every(e=>e.scrollWidth<=e.clientWidth+2||getComputedStyle(e).display==='inline')"),(l,g,step(o));assert len(o.get_attribute('.spk.big','data-t'))>5 and o.get_attribute('.spk.big','data-l')==l
        if step(o)=='end':break
        o.evaluate('act.gN();draw()');n+=1;assert n<20
      assert n>=14,(l,g,n);o.evaluate('act.gEnd();draw()')
  a=[p.evaluate('window.__ops||0') for p in pages];pump(6);assert a==[p.evaluate('window.__ops||0') for p in pages],'write loop'
  bad=[x for x in log if 'auth/invalid-credential' not in x and 'Access is denied for this document' not in x];assert not bad,bad;print('guide ok')
'''
exec(compile(head+body,'guide','exec'),{'__name__':'x','here':here,'time':time,'IP':IP,'AN':AN,'re':re})
