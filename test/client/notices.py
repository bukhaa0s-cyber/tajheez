"""Tapping a notice (in the list or on the phone) opens what it is about; deleting and the 12-hour limit."""
import os,re,pathlib,time
os.environ['PW_EXPERIMENTAL_SERVICE_WORKER_NETWORK_EVENTS']='1' # sw.js fetches too
here=pathlib.Path(__file__).resolve().parent;src=(here/'walk.py').read_text()
i=src.index("  o,s,w,x=[go(dev())");head=src[:i].replace("pathlib.Path(__file__).resolve().parents[2]","here.parents[1]").replace("pathlib.Path(__file__).parent","here")
body='''
  now=int(time.time()*1000);o=go(dev());o.click('[data-a=google]');pump(3)
  sp=[{'id':'s1','type':'bed','name':None,'off':[],'more':[],'things':[]}]
  def unit(i,n,**k):DB['units/%d'%i]={'kind':'turn','gone':1,'bk':None,'nd':None,'dmg':None,'rep':[],'back':0,'late':[],'spent':0,'ins':{},'rpt':None,'done':[],'ph':{},'sup':{},'scent':None,'chat':[],'redo':None,'t0':0,'t1':0,'id':i,'name':n,'next':'','st':'ready','spaces':sp,'team':['W1'],'q':None,'co':'13:00','ci':'17:00','who':'','see':['W1'],**k}
  unit(1,'Homey Inn');unit(2,'Waha Grand',st='doing',who='W1',see=['W1'],rpt={'t':now,'bad':0},ins={'s1':{'ph':None,'ok':'ok','dm':[]}},t0=now);unit(3,'Waha')
  DB['issues/i1']={'id':11,'u':2,'type':'leak','t':now,'ph':None,'n':None,'bk':None}
  def nt(i,k,u=None,n='',t=0):DB['inbox/boss/items/'+i]={'k':k,'u':u,'n':n,'t':now-t}
  nt('a','msg',2,'Waha Grand',1);nt('b','report',2,'Waha Grand',2);nt('c','issue',2,'Waha Grand',3);nt('d','low',2,'Waha Grand',4);nt('e','join',None,'Ali',5);nt('f','co',None,'Waha Grand',6);nt('g','book',None,'Waha، 1 يناير إلى 3 يناير',7);nt('old','msg',1,'Homey Inn',13*36e5)
  pump(3);at=lambda p=None:(p or o).evaluate("[S.open,S.tab,S.bell].join()")
  o.click('[data-a=bell]');pump();assert o.locator('.nt').count()==7,o.locator('.nt').count();o.screenshot(path=str(out/'n1.png'),full_page=True)
  for k,want,el in[('a','2,units,0','chat'),('b','2,units,0','rep'),('c',',issues,0','is-11'),('d',',buy,0',None),('e',',team,0',None),('f','2,units,0',None),('g','3,units,0',None)]:
    if not o.evaluate('S.bell'):o.click('button.bell[data-a=bell]')
    o.click(f'.nt[data-v="{k}"]');o.wait_for_timeout(150);assert at()==want,(k,at())
    if el:assert o.evaluate("e=>{const r=document.getElementById(e).getBoundingClientRect();return r.top<innerHeight&&r.bottom>0}",el),(k,el)
  # delete one, reopen the app: still gone; delete all
  o.click('button.bell[data-a=bell]');o.click('.nx[data-v=d]');assert o.locator('.nt').count()==6;go(o);pump(3);o.click('[data-a=bell]');assert o.locator('.nt').count()==6;o.click('[data-a=hideAll]');assert o.locator('.nt').count()==0 and 'ما فيه إشعارات' in T(o)
  # a worker: a running task opens, a new one shows on the list without starting it, a finished one says so
  w=go(dev());w.evaluate("window.__g={uid:'W1',email:'w@gmail.com',name:'W'}");w.click('[data-a=google]');pump(3);DB['users/W1']['st']='on';unit(1,'Homey Inn',st='dirty')
  for i,k,u in[('m','nMsg',2),('n','nNew',1),('r','nOk',3)]:DB['inbox/W1/items/'+i]={'k':k,'u':u,'n':DB['units/%d'%u]['name'],'t':now}
  pump(4)
  for k,want in[('m','2'),('n',''),('r','')]:
    while w.evaluate('S.open')!=None:w.click('.back')
    if not w.evaluate('S.bell'):w.click('button.bell[data-a=bell]')
    w.click(f'.nt[data-v={k}]');w.wait_for_timeout(100);assert w.evaluate("''+(S.open??'')")==want and w.evaluate('S.pb')==(k=='m'),k
  pump();assert DB['units/1']['st']=='dirty' and DB['units/1']['who']=='';assert not log,log
  # the phone notice itself, through the real service worker
  ctx=b.new_context(permissions=['notifications'],viewport={'width':390,'height':844});p=ctx.new_page();other=ctx.new_page()
  p.expose_binding('__send',send);p.expose_binding('__auth',auth)
  ctx.route('https://www.gstatic.com/**',lambda r:r.fulfill(content_type='text/javascript',body=(here/'fake-firebase.js').read_text() if 'app-compat' in r.request.url else ''))
  ctx.route('https://fonts.*/**',lambda r:r.abort());ctx.route('**/config.js',lambda r:r.fulfill(content_type='text/javascript',body="const FIREBASE_CONFIG={apiKey:'t',projectId:'t'},VAPID_KEY='',PUSH_URL='',OWNER_EMAIL='o@x';"))
  p.goto(URL);p.evaluate('d=>__push(d)',DB);p.click('[data-a=google]');pages.append(p);pump(4);p.evaluate("navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready).then(()=>1)");p.wait_for_timeout(500);sw=ctx.service_workers[0]
  tap="""async([t,b])=>{await registration.showNotification(t,{body:b,data:{id:''}});const n=(await registration.getNotifications()).find(x=>x.title===t);dispatchEvent(new NotificationEvent('notificationclick',{notification:n}));await new Promise(r=>setTimeout(r,500));return (await registration.getNotifications()).length}"""
  sw.evaluate(tap,['بلاغ جديد','Waha Grand']);p.wait_for_timeout(1500);assert at(p)==',issues,0',at(p)
  sw.evaluate(tap,['رسالة من العامل','Waha Grand']);p.wait_for_timeout(1500);assert at(p)=='2,units,0',at(p)
  # the app was closed: the tap is remembered and followed after it loads
  p.evaluate("caches.open('tap').then(k=>k.put('tap',new Response(JSON.stringify({title:'وصل تقرير الدخول',body:'Waha Grand',id:'b',at:Date.now()}))))");p.goto(URL);p.wait_for_timeout(400);p.evaluate('d=>__push(d)',DB);pump(5);p.wait_for_timeout(1500);assert at(p)=='2,units,0' and p.evaluate("scrollY")>0,at(p)
  print('notices ok')
'''
exec(compile(head+body,'notices','exec'),{'__name__':'x','here':here,'time':time})
