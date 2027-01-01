"""Owner, supervisor and two workers on four separate browsers, against the stand-in backend. Run: python3 test/client/walk.py"""
from playwright.sync_api import sync_playwright
import json,pathlib,functools,threading,http.server,glob,struct,zlib,sys
root=pathlib.Path(__file__).resolve().parents[2];here=pathlib.Path(__file__).parent;out=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else here
class H(http.server.SimpleHTTPRequestHandler):
  def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=str(root/'public')));threading.Thread(target=srv.serve_forever,daemon=True).start();URL=f'http://127.0.0.1:{srv.server_port}/index.html'
def png():
  c=lambda t,d:struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d));return b'\x89PNG\r\n\x1a\n'+c(b'IHDR',struct.pack('>IIBBBBB',60,40,8,2,0,0,0))+c(b'IDAT',zlib.compress((b'\0'+b'\x50\x80\x70'*60)*40))+c(b'IEND',b'')
P={'name':'p.png','mimeType':'image/png','buffer':png()}
DB={};AU={};pages=[];log=[]
def send(src,ops):
  for o in ops:
    if o['t']=='set':DB[o['p']]=o['d']
    elif o['t']=='del':DB.pop(o['p'],None)
    elif o['t']=='mrg':
      for k,v in o['d'].items():c=DB.setdefault(o['p'],{});c[k]=c.get(k,0)+v['__i'] if isinstance(v,dict) and '__i' in v else v
    else:
      if o['p'] not in DB:log.append('update of missing '+o['p']);continue
      for k,v in o['d'].items():DB[o['p']][k]=v
  todo.append(src['page'])
def auth(src,op,m,p):
  if op=='new':
    if m in AU:return{'code':'auth/email-already-in-use'}
    AU[m]=(p,'u%d'%(len(AU)+1));return{'uid':AU[m][1]}
  if op=='pass':
    k=next(k for k,v in AU.items() if v[1]==m);AU[k]=(p,m);return{}
  return{'uid':AU[m][1]} if m in AU and AU[m][0]==p else{'code':'auth/invalid-credential'}
todo=[];rings=[]
with sync_playwright() as pw:
  exe=(glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')+[None])[0];b=pw.chromium.launch(executable_path=exe,args=['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream'])
  def pump(n=3):
    for _ in range(n):
      pages[0].wait_for_timeout(260)
      todo.clear()
      for p in pages:p.evaluate('d=>window.__push&&__push(d)',json.loads(json.dumps(DB)))
  def dev(w=390):
    c=b.new_context(viewport={'width':w,'height':844},service_workers='block');c.add_init_script("localStorage.getItem('tajheez-guide')||localStorage.setItem('tajheez-guide','{\"done\":1}')");p=c.new_page();p.set_default_timeout(5000)
    p.on('pageerror',lambda e:log.append(str(e)));p.on('console',lambda m:m.type=='error' and 'Failed to load' not in m.text and log.append(m.text))
    p.expose_binding('__send',send);p.expose_binding('__auth',auth)
    p.route('https://www.gstatic.com/**',lambda r:r.fulfill(content_type='text/javascript',body=(here/'fake-firebase.js').read_text() if 'app-compat' in r.request.url else ''))
    p.route('**/config.js',lambda r:r.fulfill(content_type='text/javascript',body="const FIREBASE_CONFIG={apiKey:'t',projectId:'t'},VAPID_KEY='',PUSH_URL='https://push.test/',OWNER_EMAIL='o@x';"));p.route('https://push.test/**',lambda r:(rings.append(json.loads(r.request.post_data)) if r.request.method=='POST' else None,r.fulfill(status=200,headers={'access-control-allow-origin':'*','access-control-allow-headers':'*'})));p.route('https://fonts.*/**',lambda r:r.abort())
    pages.append(p);return p
  def go(p):p.goto(URL,wait_until='domcontentloaded');p.wait_for_timeout(200);p.evaluate('d=>__push(d)',DB);pump(1);return p
  T=lambda p:p.inner_text('#app')
  def tab(p,k):
    p.click('.nav [data-v=%s]'%(k if k in('units','flats','more') else 'more'))
    if k not in('units','flats','more'):p.click(f'.rows [data-v={k}]')
  def form(p):
    if p.locator('#addsup').count()==0:p.click('[data-a=nf]')
  o,s,w,x=[go(dev()) for _ in range(4)]
  assert 'الدخول بحساب Google' in T(o);o.screenshot(path=out/'f1.png')
  o.click('[data-a=google]');pump();o.screenshot(path=out/'f0.png');assert DB['users/OWN']['r']=='owner'
  # accounts
  def login(p,t,c):
    if p.locator('#ftel').count()==0:p.click('[data-a=page][data-v=tel]')
    p.fill('#ftel',t);p.fill('#fpin',c);p.click('#login button.btn, #login button:not([data-a])');pump()
  tab(o,'team');form(o);o.click('#a-sup');o.fill('#fname','سالم');o.fill('#ftel','0500000001');o.click('#addsup button.btn');pump(4)
  code=o.inner_text('.code');assert len(code)==6 and DB['users/u1']['r']=='sup',DB;assert 'سالم' in T(o)
  login(s,'0500000001','111111');assert DB.get('users/u1');assert s.locator('#fpin').count()==1
  login(s,'0500000001',code);assert s.locator('.nav').count(),T(s)
  def reg(p,n,t,c,l):
    p.click(f'[data-a=flang][data-v={l}]');p.click('[data-a=page][data-v=tel]');p.click('[data-a=page][data-v=reg]');p.fill('#fname',n);p.fill('#ftel',t);p.fill('#fpin',c);p.click('form button.btn, form button:not([data-a])');pump()
  reg(w,'Karim','0500000002','222222','ur');reg(x,'Rafiq','0500000003','333333','bn')
  K=next(k[6:] for k,v in DB.items() if k.startswith('users/') and v['name']=='Karim');X=next(k[6:] for k,v in DB.items() if k.startswith('users/') and v['name']=='Rafiq')
  assert DB['users/'+K]['st']=='new' and w.locator('[data-a=begin]').count()==0;w.screenshot(path=out/'f2.png')
  tab(s,'team');s.click(f'[data-a=accept][data-v={K}]');pump();s.click(f'[data-a=accept][data-v={X}]');pump()
  assert DB['users/'+K]['st']=='on' and DB['users/'+X]['st']=='on'
  # supervisor adds a worker himself, but cannot add supervisors
  form(s);assert s.locator('#a-sup').count()==0;s.click('[data-a=tl]');s.fill('#fname','Anwar');s.fill('#ftel','0500000004');s.click('#a-bn');s.screenshot(path=out/'g1.png',full_page=True);s.click('#addsup button.btn');pump(4);c4=s.inner_text('.code')
  A=next(v for k,v in DB.items() if k.startswith('users/') and v['name']=='Anwar');assert (A['r'],A['st'],A['lang'])==('work','on','bn')
  y=go(dev());login(y,'0500000004',c4);assert 'কাজ' in T(y),T(y)
  tab(o,'team');form(o);o.click('#a-work');o.click('[data-a=tl]');o.fill('#fname','Hasan');o.fill('#ftel','0500000005');o.screenshot(path=out/'g2.png',full_page=True);o.click('#addsup button.btn');pump(4)
  assert any(v.get('name')=='Hasan' and v['r']=='work' for v in DB.values())
  # by Gmail: an added supervisor goes straight in, an unknown account waits for approval
  form(o);o.click('#a-sup');o.fill('#fname','Mona');o.fill('#ftel','Mona@gmail.com');o.click('#addsup button.btn');pump();assert DB['invites/mona@gmail.com']['r']=='sup' and 'mona@gmail.com' in T(o)
  z=go(dev());z.evaluate("window.__g={uid:'G1',email:'mona@gmail.com',name:'M'}");z.click('[data-a=google]');pump(4);assert DB['users/G1']['r']=='sup' and DB['users/G1']['st']=='on' and DB['users/G1']['name']=='Mona' and 'invites/mona@gmail.com' not in DB and z.locator('.nav').count()==1
  tab(z,'more');z.click('[data-a=exit]');pump();z.evaluate("window.__g={uid:'G2',email:'x@gmail.com',name:'X Man'}");z.click('[data-a=google]');pump(4);assert (DB['users/G2']['r'],DB['users/G2']['st'])==('work','new') and 'X Man' in T(o);o.click('[data-a=reject][data-v=G2]');pump();o.screenshot(path=out/'g3.png',full_page=True)
  # owner sets up a unit and sends it
  tab(o,'units');tab(o,'flats');o.click('[data-a=newU] >> nth=0');o.fill('[id="e:name"]','شقة 5');o.click('[data-a=tpl][data-v="1"]');o.click('[data-a=saveU]');pump()
  uk=next(k for k in DB if k.startswith('units/'));u=uk[6:];sid=[z['id'] for z in DB[uk]['spaces']]
  assert 'شقة 5' not in T(w),'not sent yet' if DB[uk]['who'] else ''
  # the guest is still inside: the worker is told to wait, then to start
  o.click('[data-a=nt]');o.click('#g-1');o.click(f'[id="t-{K}"]');o.click('[data-a=out]');pump();assert DB[uk]['who']==K and DB[uk]['gone']==0 and DB[uk]['see']==[K]
  kinds=lambda:[v['k'] for k,v in DB.items() if k.startswith(f'inbox/{K}/')];assert kinds()==['nSoon']
  assert 'شقة 5' in T(w) and w.locator('[data-a=begin]').count()==0
  o.click(f'[data-a=open][data-v="{u}"]')
  o.click('#left');pump();assert DB[uk]['gone']>0 and sorted(kinds())==['nOut','nSoon'] and w.locator('[data-a=begin]').count()==1;o.click('.back');pump()
  assert 'شقة 5' in T(w) and 'شقة 5' not in T(x) and 'شقة 5' in (tab(s,'units') or T(s))
  # worker: entry report, then the work
  def photo(i,p=None,n=2,shut='#camx'):
    p=p or w;p.click(f'[id="p-{i}"]');p.wait_for_selector('.shot:not([disabled])')
    for _ in range(n):p.click('#shot');p.wait_for_timeout(60)
    p.click(shut);pump(1);assert p.locator('#cam').count()==0
  w.click(f'[data-a=begin][data-v="{u}"]');pump()
  photo('in:'+sid[0]);w.click(f'#cb-{sid[0]}');w.click(f'#dy-{sid[0]}-0-leak');photo(f'dm:{sid[0]}:0')
  # a message arrives while the camera is open: the photo must still land
  w.click(f'[id="p-in:{sid[1]}"]');w.wait_for_selector('.shot:not([disabled])');y0=w.evaluate('scrollY');w.click('#shot')
  DB[uk]['name']='شقة 5 ب';pump(2);w.click('#shot');pump(3);w.screenshot(path=out/'cam.png')
  assert w.inner_text('.cn')=='2/5' and w.locator('.cok:visible').count()==1
  for _ in range(4):w.click('#shot',force=True);w.wait_for_timeout(60)
  assert w.inner_text('.cn')=='5/5';w.click('[data-d="4"]');assert w.inner_text('.cn')=='4/5';w.click('.cok');assert abs(w.evaluate('scrollY')-y0)<3 and w.evaluate("document.activeElement.id")=='p-in:'+sid[1];pump(3)
  q=DB[uk]['ins'][sid[1]]['ph'];assert len(q)==4 and len(set(q))==4 and all(z.startswith('ph:') and 'photos/'+z[3:] in DB for z in q) and 'شقة 5 ب' in T(w),q
  # a place without a photo stops the report; everything else is fine unless marked
  w.click('#rgo');pump();assert DB[uk]['rpt'] is None and w.locator('#need').count()==1;w.evaluate('S.show=0')
  for z in sid[2:]:photo('in:'+z,n=1)
  w.click('#rgo');pump();assert DB[uk]['rpt'],T(w)
  assert any(v.get('k')=='report' for v in DB.values()),'no report notice'
  o.click('[data-a=bell]');pump();assert 'وصل تقرير الدخول' in T(o);o.screenshot(path=out/'f3.png');o.click('.back');pump()
  o.click(f'[data-a=open][data-v="{u}"]');pump(2);n=o.locator('img[src^="data:image/jpeg"]').count();assert n>=2,n
  o.fill('textarea,#msg','انتبه للنافذة') if o.locator('textarea,#msg').count() else None
  def fill(p=None):
    q=p or w;q.evaluate('S.full=1;draw()')
    for i in range(q.locator('[data-c]').count()):q.locator('[data-c]').nth(i).check()
    for i in q.evaluate("[...document.querySelectorAll('[data-a=cam]')].map(x=>x.dataset.v)"):
      if i!='iss':photo(i,q)
    for k in['tissue','toilet','shampoo','soap']:
      if q.locator('#ok-'+k).count():q.click('#ok-'+k)
    if q.locator('#s-good').count():q.click('#s-good')
  assert w.locator('#fin').count()==0 and w.locator('#sdone').count()==1
  w.evaluate('S.full=1;draw()');w.click('#fin');assert DB[uk]['st']=='doing' and w.locator('.todo').count()>0
  fill();w.click('#no-water');w.click('#i-stain');w.click(f'#iw-{sid[1]}');photo('iss');w.click('#isend');pump()
  assert any(k.startswith('issues/') for k in DB) and any(k.startswith('low/') for k in DB)
  w.screenshot(path=out/'f4.png',full_page=True);w.click('#fin');pump();assert DB[uk]['st']=='review',T(w)
  # supervisor sends one thing back, worker redoes it, supervisor approves
  s.click(f'[data-a=open][data-v="{u}"]');pump(2);s.screenshot(path=out/'f5.png',full_page=True)
  s.click(f'#rv-{sid[0]}');s.click(f'[data-a=rj][data-v="{sid[0]}.linen"]');s.click('[data-a=redo]');pump();assert DB[uk]['redo'] and DB[uk]['st']=='dirty',DB[uk]['st']
  if w.locator(f'[data-a=begin][data-v="{u}"]').count():w.click(f'[data-a=begin][data-v="{u}"]')
  pump(1);assert w.locator('[data-c]').count()==1,w.locator('[data-c]').count();fill();w.click('#fin');pump();assert DB[uk]['st']=='review'
  if s.locator(f'[data-a=open][data-v="{u}"]').count():s.click(f'[data-a=open][data-v="{u}"]')
  s.click('[data-a=approve]');pump();assert DB[uk]['st']=='ready' and sum(k.startswith('log/') for k in DB)==1
  assert s.locator('.unit').count()==0,'an approved unit leaves the today page'
  if s.locator('.log').count()==0:tab(s,'flats');s.click(f'[data-a=open][data-v="{u}"]')
  s.click('.log summary');pump(2);assert s.locator('.log img[src^="data:image/jpeg"]').count()>=4
  # everything big is a separate photo document
  assert {r.get('to') for r in rings}>={'boss',K},rings
  assert all(f"inbox/{r['to']}/items/{r['id']}" in DB for r in rings if 'to' in r)
  assert o.evaluate("cloud.img('ph:'+(Date.now()-91*864e5).toString(36)+'_a')").startswith('data:image/svg')
  assert not any('data:image' in json.dumps(v) for k,v in DB.items() if not k.startswith('photos/'))
  big=max(len(json.dumps(v)) for v in DB.values());assert big<900000
  # a Qisma booking: unit linked, two workers set for it, one press when the guest leaves
  import datetime;D=lambda n:(datetime.datetime.now(datetime.UTC)+datetime.timedelta(hours=3,days=n)).strftime('%Y-%m-%d')
  DB['qisma/now']={'at':1,'ok':int(__import__('time').time()*1000),'units':[{'id':'u_waha','name':'Waha Grand'}],'list':[{'id':'b1','u':'u_waha','in':D(-2),'out':D(0),'p':'Booking'},{'id':'b2','u':'u_waha','in':D(1),'out':D(3),'p':'Airbnb'}]};pump()
  if s.locator('.back').count():s.click('.back')
  tab(s,'units');assert 'خروج الضيوف' not in T(s);assert 'Booking' in T(s) and 'الدخول' in T(s) and 'ليلتين' in T(s);s.screenshot(path=out/'k0.png',full_page=True);s.click('[data-a=fromQ]');assert s.input_value('[id="e:name"]')=='Waha Grand'
  s.click(f'#m-{K}');s.click(f'#m-{X}');s.click('[data-a=tpl][data-v="1"]');s.screenshot(path=out/'k1.png');s.click('[data-a=saveU]');pump()
  wk=next(k for k,v in DB.items() if k.startswith('units/') and v['name']=='Waha Grand');assert DB[wk]['q']=='u_waha' and sorted(DB[wk]['team'])==sorted([K,X])
  s.click('.back');tab(s,'units')
  DB['qisma/now']['list']+=[{'id':'old','u':'u_waha','in':D(-4),'out':D(-2),'p':'Booking'},{'id':'y','u':'u_waha','in':D(-3),'out':D(-1),'p':'Booking'}];DB['qisma/now']['list'][0]['in']=D(-1);pump();assert s.locator('[data-a=bout]').count()==1 and s.get_attribute('[data-a=bout]','data-v')=='b1','old checkout shown while a newer guest is inside'
  s.screenshot(path=out/'k2.png',full_page=True);n0=len(rings);s.click('[data-a=bout]');pump()
  assert DB[wk]['st']=='dirty' and DB[wk]['who']=='' and sorted(DB[wk]['see'])==sorted([K,X]) and 'outs/b1' in DB and DB[wk]['bk']['p']=='Booking' and 'غداً' in DB[wk]['next']
  assert {r['to'] for r in rings[n0:]}=={K,X},rings[n0:]
  assert 'Waha Grand' in T(w) and 'Waha Grand' in T(x) and 'Waha Grand' not in T(y);s.screenshot(path=out/'k3.png',full_page=True)
  x.click('[data-a=begin]');pump();assert DB[wk]['who']==X and DB[wk]['see']==[X] and 'Waha Grand' not in T(w) and 'خروج الضيوف' not in T(s);x.click('[data-a=close]')
  for q in(s,o):
    if q.locator('.back').count():q.click('.back')
  # still signed in after closing the page; lock takes effect at once
  go(w);pump(3);assert w.locator('#fpin').count()==0
  if s.locator('[data-a=close]').count():s.click('[data-a=close]')
  tab(s,'team');s.click(f'[data-a=ask][data-v={K}]') if s.locator(f'[data-a=ask][data-v={K}]').count() else None
  s.click(f'[data-a=lock][data-v={K}]');pump();assert DB['users/'+K]['st']=='off' and w.locator('[data-a=begin]').count()==0 and 'شقة 5' not in T(w);w.screenshot(path=out/'f6.png')
  # new code for a worker: old one stops, his tasks follow him
  DB[uk].update(who=X,see=[X],st='dirty');[p.evaluate('d=>__push(d)',DB) for p in pages];pump()
  s.click(f'[data-a=fresh][data-v={X}]');pump(4);c2=s.inner_text('.code');N=DB[uk]['who'];assert N!=X and DB['logins/0500000003']['v']==2 and DB['users/'+X]['st']=='off'
  assert s.locator(f'text=Rafiq').count()==1;x.click('[data-a=exit]');pump();login(x,'0500000003','333333');assert x.locator('#fpin').count()==1
  login(x,'0500000003',c2);assert x.locator('#fpin').count()==0 and 'شقة 5' in T(x),T(x)
  # quiet when nothing changes (no write loops)
  a=[p.evaluate('window.__ops||0') for p in pages];pump(6);assert a==[p.evaluate('window.__ops||0') for p in pages],'write loop'
  assert w.evaluate('document.documentElement.scrollWidth')==390
  if s.locator('[data-a=close]').count():s.click('[data-a=close]')
  DB[uk]['st']='ready';pump()
  if o.locator('[data-a=close]').count():o.click('[data-a=close]')
  # deleting a unit: asked on its own page, only the main supervisor, with everything that belongs to it; "no" changes nothing
  tab(s,'flats');s.click(f'[data-a=open][data-v="{u}"]');assert s.locator('[data-a=askS]').count()==0
  tab(o,'flats');o.click(f'[data-a=open][data-v="{u}"]');o.click('[data-a=askS][data-v=unit]');assert 'شقة 5 ب' in o.inner_text('#del') and 'مهمة شغالة' not in o.inner_text('#del');o.click('#del [data-a=askS]');pump();assert uk in DB and o.locator('#del').count()==0
  o.click('[data-a=askS][data-v=unit]');o.click('[data-a=delU]');pump(4);assert uk not in DB and not any(k.startswith(('photos/','log/')) and v['u']==int(u) for k,v in DB.items()) and o.locator('.unit').count()==1
  # a unit with a running task and a Qisma booking: the worker's list empties, and the unit does not come back as "waiting to be added"
  DB[wk].update(st='doing',who=N,see=[N]);pump();assert 'Waha Grand' in T(x);o.click(f'[data-a=open][data-v="{wk[6:]}"]');o.click('[data-a=askS][data-v=unit]');assert 'مهمة شغالة عند Rafiq' in o.inner_text('#del');o.click('[data-a=delU]');pump(4);assert wk not in DB and 'Waha Grand' not in T(x) and 'outs/hide-u_waha' in DB
  tab(o,'units');assert o.locator('[data-a=fromQ]').count()==0;tab(o,'flats');o.click('[data-a=newU]');assert o.locator('[id="q-u_waha"]').count()==1;o.click('.back')
  DB['qisma/now']['units'].append({'id':'u9','name':'شقة ثانية'});pump();tab(o,'units');o.click('[data-a=hideQ][data-v=u9]');pump();assert o.locator('[data-a=fromQ]').count()==0 and 'outs/hide-u9' in DB
  # deleting a person: only the main supervisor; he is signed out at once, and his number can be added again
  tab(s,'team');assert s.locator('[data-v^="del:"]').count()==0;tab(o,'team');o.click(f'[data-a=ask][data-v="del:{N}"]');assert 'ينحذف من الفريق' in T(o);o.click('[data-a=ask][data-v="0"]');pump();assert DB['users/'+N]['st']=='on'
  o.click(f'[data-a=ask][data-v="del:{N}"]');o.click(f'[data-a=delP][data-v="{N}"]');pump(4);assert 'users/'+N not in DB or (DB['users/'+N]['st'],DB['users/'+N]['moved'])==('off','x');assert 'Rafiq' not in o.inner_text('#app .panel:has(h2)') and DB['logins/0500000003']['v']==3 and 'Rafiq' not in T(s).replace('انحذف Rafiq','')
  assert x.locator('[data-a=begin]').count()==0;form(o);o.click('#a-work');o.click('[data-a=tl]') if o.locator('[data-a=tl]').count() else None;o.fill('#fname','Rafiq 2');o.fill('#ftel','0500000003');o.click('#addsup button.btn');pump(4);c6=o.inner_text('.code')
  if x.locator('[data-a=exit]').count():x.click('[data-a=exit]')
  pump();login(x,'0500000003',c2);assert x.locator('#fpin').count()==1;login(x,'0500000003',c6);assert x.locator('#fpin').count()==0 and 'Rafiq 2' in T(x),T(x)
  bad=[e for e in log if 'auth/invalid-credential' not in e];assert not bad,bad;print('ok',len(DB),'biggest doc',big)
