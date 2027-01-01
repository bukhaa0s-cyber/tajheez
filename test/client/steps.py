"""The cleaner's screen: work in the right order, listening, voice messages, how-it-should-look photos, what to bring, next days, my month."""
import re,pathlib,time,datetime
here=pathlib.Path(__file__).resolve().parent;src=(here/'walk.py').read_text()
i=src.index("  o,s,w,x=[go(dev())");head=src[:i].replace("pathlib.Path(__file__).resolve().parents[2]","here.parents[1]").replace("pathlib.Path(__file__).parent","here")
body='''
  now=int(time.time()*1000);D=lambda n:(datetime.datetime.now(datetime.UTC)+datetime.timedelta(hours=3,days=n)).strftime('%Y-%m-%d')
  heard=[]
  def api(r):
    d=json.loads(r.request.post_data or '{}') if r.request.method=='POST' else {};h={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
    if 'hear' in d:heard.append(d['hear']);return r.fulfill(status=200,headers=h,content_type='application/json',body=json.dumps({'o':'النص المسموع','t':'আগামীকাল আসুন' if d['hear']['to']=='bn' else 'بكرة أجي'}))
    if 'tr' in d:return r.fulfill(status=200,headers=h,content_type='application/json',body=json.dumps({'t':['ترجمة']*len(d['tr']['texts'])}))
    r.fulfill(status=200,headers=h)
  _dev=dev
  def dev(w=390):
    p=_dev(w);p.unroute('https://push.test/**');p.route('https://push.test/**',api);return p
  o=go(dev());o.click('[data-a=google]');pump(3)
  DB['users/W1']={'r':'work','name':'Rafiq','tel':'w1@gmail.com','st':'on','lang':'bn','seen':now,'bell':0}
  sp=[{'id':'s1','type':'bed','name':None,'off':[],'more':[{'id':'m1','n':{'txt':'سقي النبات','from':'ar','tr':{'bn':'গাছে পানি দিন'},'st':{}}},{'id':'m2','n':{'txt':'سكّر الباب وتأكد إن القفل الذكي قفل','from':'ar','tr':{'bn':'দরজা বন্ধ করুন'},'st':{}}},{'id':'m3','n':{'txt':'عبّي الشاي','from':'ar','tr':{'bn':'চা ভরুন'},'st':{}},'st':3}],'things':[{'id':'g0','k':'xpillow','q':2}]},{'id':'s2','type':'bath','name':None,'off':[],'more':[],'things':[{'id':'g0','n':{'txt':'غسالة ونشافة','from':'ar','tr':{},'st':{}},'q':1}]},{'id':'s3','type':'kitchen','name':None,'off':[],'more':[],'things':[]},{'id':'s4','type':'living','name':None,'off':[],'more':[],'things':[]}]
  DB['units/1']={'kind':'turn','gone':1,'bk':None,'nd':None,'dmg':None,'rep':[],'back':0,'late':[],'spent':0,'ins':{},'rpt':None,'done':[],'ph':{},'sup':{},'scent':None,'chat':[],'redo':None,'t0':0,'t1':0,'id':1,'name':'Homey Inn','next':'','st':'ready','spaces':sp,'team':['W1'],'who':'','see':['W1'],'q':'q1','co':'13:00','ci':'17:00','bring':['shampoo','tissue']}
  DB['qisma/now']={'at':now,'ok':now,'units':[{'id':'q1','name':'Homey Inn'}],'list':[{'id':'b1','u':'q1','in':D(-2),'out':D(0),'p':'Booking'}]}
  DB['plan/W1']={'at':now,'list':[{'b':'b1','n':'Homey Inn','d':D(0),'t':'13:00','same':0},{'b':'b7','n':'Waha Grand','d':D(2),'t':'13:00','same':1}]};DB['stats/W1/m/'+D(0)[:7]]={'n':7,'first':6}
  w=go(dev());w.context.grant_permissions(['microphone']);w.evaluate("window.__g={uid:'W1',email:'w1@gmail.com',name:'R'}");w.click('[data-a=google]');pump(3);T=lambda p:p.inner_text('#app')
  assert 'Waha Grand' in w.inner_text('#plan') and '1:00 PM' in w.inner_text('#plan') and 'Booking' not in T(w) and w.inner_text('#mine').count('7')==1 and '6' in w.inner_text('#mine');w.screenshot(path=out/'s1.png',full_page=True)
  # supervisor: a photo of how the bedroom should look
  def shoot(p,i,n=2):
    p.click(f'[id="p-{i}"]');p.wait_for_selector('.shot:not([disabled])')
    for _ in range(n):p.click('#shot');p.wait_for_timeout(60)
    p.click('#camx');pump(1)
  o.context.grant_permissions(['camera','microphone']);tab(o,'flats');o.click('[data-a=open][data-v="1"]');o.click('[data-a=det]');o.click('[data-a=edit]');o.click('[data-a=opS][data-v=s1]');shoot(o,'ref:s1',1);o.screenshot(path=out/'s2.png',full_page=True);o.click('[data-a=saveU]');pump()
  R=DB['units/1']['spaces'][0]['ref'];assert len(R)==1 and R[0].startswith('ph:ref') and DB['photos/'+R[0][3:]]['t']==4102444800000,R
  o.click('.back');tab(o,'units');o.click('[data-a=bout]');pump();N=[z for k,z in DB.items() if k.startswith('inbox/W1/')][0];assert N['n'].startswith('Homey Inn، ') and 'শ্যাম্পু' in N['n'],N
  assert w.locator('.bring').count()==1 and 'টিস্যু' in w.inner_text('.bring') and 'Homey Inn' not in w.inner_text('#plan');w.screenshot(path=out/'s3.png',full_page=True)
  w.click('[data-a=begin]')
  # entry report: one photo of each place is enough, and nothing has to be said about a place that is fine
  assert w.locator('.wait#rgo').count()==1
  for z in('s1','s2','s3','s4'):shoot(w,'in:'+z,1)
  w.screenshot(path=out/'s4.png',full_page=True);assert w.locator('.wait#rgo').count()==0;w.click('#rgo');pump();assert {k:v['ok'] for k,v in DB['units/1']['ins'].items()}=={'s1':'ok','s2':'ok','s3':'ok','s4':'ok'} and DB['units/1']['rpt']['bad']==0
  # the order, whatever the room
  order=w.evaluate("steps(cur(),'bn').map(s=>s.ks.map(k=>k.split('.').pop()))");flat=[k for s in order for k in s];ix=flat.index
  assert order[0]==['vent','search','strip'] and order[1]==['washer','spray'],order
  assert ix('spray')<ix('dishes')<ix('linen')<ix('arrange')<ix('dust')<ix('sanitize')<ix('towels')<ix('all')<ix('floor')<ix('m2') and flat[-1]=='m2' and 'm3' in order[2] and 'm1' in order[3],order
  # one step fills the screen: its tasks, one speaker, one "done"
  at=lambda:w.get_attribute('.panel.one','id');assert at()=='q-1' and w.locator('.prog button').count()==11 and w.locator('.lst>div').count()==3 and w.locator('[data-c]').count()==0 and w.locator('#sdone').count()==1;w.screenshot(path=out/'s5.png',full_page=True)
  w.click('#sdone');pump();assert at()=='q-2' and DB['units/1']['done']==['vent','search','strip'] and list(DB['units/1']['lack']['_t'])==['1'],(at(),DB['units/1']['done']);w.screenshot(path=out/'s6.png')
  # back to a finished step, and on again; looking ahead changes nothing
  w.click('.pv');assert at()=='q-1' and w.locator('.pv').count()==0;w.click('#sdone');assert at()=='q-2';w.click('[data-a=seg][data-v="4"]');assert w.locator('.ref').count()==1 and w.locator('.lst>div').count()==3;w.screenshot(path=out/'s7.png');w.click('[data-a=seg][data-v="2"]');w.click('#sdone');pump();assert at()=='q-3' and DB['units/1']['done'][3:]==['washer','s2.spray']
  # the old list with every step is one press away, and back
  w.click('[data-a=full]');assert w.locator('.stp').count()==11 and w.locator('[id="c-s3.dishes"]').count()==1;w.click('[data-a=full]');assert at()=='q-3'
  # listening: no Bengali voice on this phone, so the app's own speaking program answers
  w.evaluate("window.__n=0;const s=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){window.__n++;window.__len=(window.__len||0)+this.buffer.duration;return s.apply(this,a)};0")
  has=w.evaluate("!!speech.voice('bn')");w.click('.spk.big');w.wait_for_function('window.__n>0',timeout=20000);assert w.locator('.spk.on').count()==1 and not has;w.click('.spk.on');assert w.locator('.spk.on').count()==0
  for l in('ar','en','ur','bn','am'):
    w.evaluate("window.__n=0;window.__len=0");w.evaluate("l=>speech.load().then(()=>speech.say(T[l].floor,l,null))",l);w.wait_for_function('window.__n>0',timeout=20000);assert w.evaluate('window.__len')>.5,l;w.evaluate('speech.stop()')
  # voice message to the supervisor: arrives as sound, with the words and the translation
  w.click('.pb');w.click('#mic-chat');w.wait_for_selector('#rec.on');w.wait_for_timeout(1500);w.screenshot(path=out/'s8.png');w.click('#rec .ok');w.wait_for_timeout(500);pump(3)
  C=DB['units/1']['chat'];assert len(C)==1 and C[0]['n']['v'].startswith('ph:') and C[0]['n']['s']>=1 and DB['photos/'+C[0]['n']['v'][3:]]['d'].startswith('data:audio/'),C
  o.click('[data-a=open][data-v="1"]');pump(4);assert o.locator('#chat .aud').count()==1 and 'بكرة أجي' in o.inner_text('#chat') and heard[-1]=={'id':C[0]['n']['v'][3:],'from':'bn','to':'ar'},heard;o.locator('#chat').screenshot(path=out/'s9.png')
  o.evaluate("window.__n=0;const s=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){window.__n++;return s.apply(this,a)};0");o.click('#chat .aud');o.wait_for_function('window.__n>0',timeout=8000)
  # a new message shows on the red button while the worker is on a step
  w.click('[data-a=prob]');assert at()=='q-3' and w.locator('.pb i').count()==0;o.click('#mic-chat');o.wait_for_selector('#rec.on');o.wait_for_timeout(1000);o.click('#rec .ok');o.wait_for_timeout(400);pump(4);assert w.locator('.pb i').count()==1;w.click('.pb');pump();assert 'আগামীকাল আসুন' in w.inner_text('#chat') and w.locator('#chat .spk').count()==1,w.inner_text('#chat')
  # cancelling sends nothing; a voice note goes with a damage
  w.click('#mic-chat');w.wait_for_selector('#rec.on');w.wait_for_timeout(800);w.click('#rec .cx');pump();assert len(DB['units/1']['chat'])==2
  w.click('#i-leak');shoot(w,'iss',1);w.click('#mic-iss');w.wait_for_selector('#rec.on');w.wait_for_timeout(1000);w.click('#rec .ok');w.wait_for_timeout(400);w.click('#isend');pump(2);I=[z for k,z in DB.items() if k.startswith('issues/')][0];assert I['n']['v'].startswith('ph:') and I['n']['txt']=='',I
  # finish, approve: counted for the worker, and what ran out is brought next time
  w.click('[data-a=prob]');seen=[]
  while w.locator('#sdone').count():
    n=at();seen.append(n)
    if n=='q-8':w.click('#no-water');w.click('#lg-s1-g0');w.click('#lg-s1-g0');assert w.locator('.r[aria-pressed=true]').count()==1
    if n=='q-10':
      w.click('#sdone');assert at()=='q-10' and w.locator('.miss').count()==5,'photos first'
      for z in('s1','s2','s3','s4'):shoot(w,z)
      w.click('#s-good');assert at()=='q-10','the step stays until it is confirmed'
    w.click('#sdone');pump(1);assert len(seen)<12,seen
  assert seen==['q-%d'%i for i in range(3,12)],seen
  U=DB['units/1'];assert U['sup']=={'water':'out','tissue':'ok','toilet':'ok','shampoo':'ok','soap':'ok'} and {'s1.all','s2.all'}<=set(U['done']) and [int(k) for k in U['lack']['_t']]==list(range(1,12)),(U['sup'],U['lack'])
  w.click('#fin');pump();assert DB['units/1']['st']=='review',T(w)
  o.evaluate("window.scrollTo(0,0)");pump(2);assert o.locator('.shot1').count()==4 and o.locator('.nav').count()==0 and o.locator('.car img').count()==8;o.click('[data-a=det]');o.click('[data-a=look][data-v=s2]');o.wait_for_timeout(300);pump();assert len(DB['units/1']['spaces'][1]['ref'])==2
  # one thing goes back: the cleaner sees what and why, does only that, and photographs only that place again
  T0=dict(DB['units/1']['lack']['_t']);o.click('[data-a=det]');o.click('#rv-s1');o.click('[data-a=rj][data-v="s1.linen"]');o.fill('#rjNote','المفرش مو مشدود');o.click('.fbar [data-a=redo]');pump(4);w.click('[data-a=begin]');pump(3);w.wait_for_timeout(300);pump(1)
  assert at()=='q-4' and w.locator('.prog button').count()==2 and w.locator('.lst>div').count()==1 and 'المفرش مو مشدود' in w.inner_text('.rdo') and 'ترجمة' in w.inner_text('.rdo'),T(w);w.screenshot(path=out/'s10.png',full_page=True)
  w.click('#sdone');assert at()=='q-10' and w.locator('[data-a=cam]').count()==1;shoot(w,'s1');w.click('#sdone');w.click('#fin');pump();assert DB['units/1']['st']=='review' and DB['units/1']['back']==1 and DB['units/1']['lack']['_t']==T0,'the first times stay'
  o.click('[data-a=open][data-v="1"]');pump(2);o.click('[data-a=approve]');pump(3);G=[z for k,z in DB.items() if k.startswith('log/')][0];assert sorted(map(int,G['tl']))==list(range(1,12)) and 'أطول الخطوات' in (tab(o,'month') or pump(3) or T(o));assert DB['units/1']['bring']==['water'] and DB['stats/W1/m/'+D(0)[:7]]=={'n':8,'first':6},DB['stats/W1/m/'+D(0)[:7]]
  assert '8' in w.inner_text('#mine') and not any('data:' in json.dumps(z) for k,z in DB.items() if not k.startswith('photos/'))
  a=[p.evaluate('window.__ops||0') for p in pages];pump(6);assert a==[p.evaluate('window.__ops||0') for p in pages],'write loop'
  assert all(p.evaluate('document.documentElement.scrollWidth')==390 for p in pages);assert not log,log
  print('steps ok')
'''
exec(compile(head+body,'steps','exec'),{'__name__':'x','here':here,'time':time,'datetime':datetime})
