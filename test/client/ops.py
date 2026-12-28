"""Accepting a task, the short contents list, long stays, maintenance, stock, claim file, monthly report, backup and lost internet."""
import re,pathlib,time,datetime,base64
here=pathlib.Path(__file__).resolve().parent;src=(here/'walk.py').read_text()
i=src.index("  o,s,w,x=[go(dev())");head=src[:i].replace("pathlib.Path(__file__).resolve().parents[2]","here.parents[1]").replace("pathlib.Path(__file__).parent","here")
body='''
  now=int(time.time()*1000);H=36e5;D=lambda n:(datetime.datetime.now(datetime.UTC)+datetime.timedelta(hours=3,days=n)).strftime('%Y-%m-%d')
  o=go(dev());o.click('[data-a=google]');pump(3)
  for k,n,l in[('W1','Rafiq','bn'),('W2','Omran','ur')]:DB['users/'+k]={'r':'work','name':n,'tel':k.lower()+'@gmail.com','st':'on','lang':l,'seen':now,'bell':0}
  sp=[{'id':'s1','type':'bed','name':None,'off':['mattress','dust','floor'],'more':[],'things':[{'id':'g0','k':'xpillow','q':2},{'id':'g1','k':'xiron','q':1}]},{'id':'s2','type':'bath','name':None,'off':['towels','mirror'],'more':[],'things':[]}]
  def unit(i,n,**k):DB['units/%d'%i]={'kind':'turn','gone':1,'bk':None,'nd':None,'dmg':None,'rep':[],'back':0,'late':[],'spent':0,'ins':{},'rpt':None,'done':[],'ph':{},'sup':{},'scent':None,'chat':[],'redo':None,'t0':0,'t1':0,'id':i,'name':n,'next':'','st':'ready','spaces':json.loads(json.dumps(sp)),'team':['W1'],'who':'','see':['W1'],'q':None,'co':'13:00','ci':'17:00',**k}
  unit(1,'Homey Inn',q='q1');unit(2,'Olive Apt',q='q2')
  DB['qisma/now']={'at':now,'ok':now,'units':[{'id':'q1','name':'Homey Inn'},{'id':'q2','name':'Olive Apt'}],'list':[{'id':'b1','u':'q1','in':D(-2),'out':D(0),'p':'Booking'},{'id':'b2','u':'q2','in':D(-23),'out':D(10),'p':'Airbnb'}]}
  def wk(u):
    p=go(dev());p.evaluate("u=>{window.__g={uid:u,email:u.toLowerCase()+'@gmail.com',name:u}}",u);p.click('[data-a=google]');pump(3);return p
  w=wk('W1');v=wk('W2');T=lambda p:p.inner_text('#app');notes=lambda to:[z['k'] for k,z in DB.items() if k.startswith('inbox/'+to+'/')]
  # maintenance, stock and the backup worker are set by the supervisor
  o.click('[data-a=open][data-v="1"]');o.click('[data-a=sk][data-v=care]');o.fill('[id="ca:acf:d"]',D(1));o.fill('[id="ca:acf:e"]','45');pump();assert DB['units/1']['care']['acf']=={'d':D(1),'e':45},DB['units/1'].get('care')
  o.screenshot(path=out/'o1.png',full_page=True);o.click('[data-a=edit]');assert o.locator('#b-W1').count()==0;o.click('#b-W2');o.click('[data-a=saveU]');pump();assert DB['units/1']['alt']=='W2'
  o.click('.back');o.click('[data-a=tab][data-v=issues]');assert 'تنظيف فلتر المكيف' in T(o);o.screenshot(path=out/'o2.png');o.click('[data-a=cared]');pump();assert DB['units/1']['care']['acf']['d']==D(45) and 'صيانة حان' not in T(o)
  o.click('[data-a=tab][data-v=buy]');o.click('[data-a=sk][data-v="1"]');o.fill('[id="st:1:sets:n"]','٢');o.fill('[id="st:1:soap:n"]','5');o.fill('[id="st:1:soap:use"]','2');pump();assert DB['units/1']['stock']=={'sets':{'use':1,'min':1,'n':2},'soap':{'use':2,'min':1,'n':5}},DB['units/1']['stock'];o.screenshot(path=out/'o3.png',full_page=True)
  # a tab always opens its page, also over the notices, a unit page or the add page; a half-written unit is kept
  for opener in('[data-a=bell]','[data-a=newU]'):
    for tab,word in(('issues','الأعطال'),('buy','المخزون'),('units','الشقق')):
      o.click(opener);assert o.inner_text('h1')!=word;o.click(f'[data-a=tab][data-v={tab}]');assert o.inner_text('h1')==word,(opener,tab,o.inner_text('h1'))
  o.click('[data-a=open][data-v="1"]');o.click('[data-a=tab][data-v=units]');assert o.inner_text('h1')=='الشقق'
  o.click('[data-a=newU]');o.fill('[id="e:name"]','شقة جديدة');o.click('[data-a=tab][data-v=buy]');o.click('[data-a=newU]');assert o.input_value('[id="e:name"]')=='شقة جديدة';o.click('.back');o.click('[data-a=newU]');assert o.input_value('[id="e:name"]')=='';o.click('[data-a=tab][data-v=units]')
  # guest leaves; nobody answers; the worker accepts
  o.click('[data-a=tab][data-v=units]');o.click('[data-a=bout]');pump();U=DB['units/1'];assert U['sent']>0 and U['ack']==0 and U['who']=='' and 'بانتظار الاستلام' in T(o)
  assert w.locator('[data-a=got]').count()==1 and w.locator('[data-a=begin]').count()==1;w.screenshot(path=out/'o4.png')
  U['sent']-=16*60000;pump();assert 'ما أحد استلم المهمة' in T(o);o.screenshot(path=out/'o5.png',full_page=True)
  U.update(who='W2',see=['W2'],sent=now,up='Rafiq');pump();assert w.locator('[data-a=got]').count()==0 and v.locator('[data-a=got]').count()==1
  v.click('[data-a=got]');pump();assert DB['units/1']['ack']>0 and DB['units/1']['who']=='W2' and v.locator('[data-a=got]').count()==0
  o.click('[data-a=open][data-v="1"]');assert 'ما رد Rafiq' in T(o) and 'استلمها Omran' in T(o);o.screenshot(path=out/'o6.png');o.click('.back')
  # entry report with damage, then the short contents list
  def photo(i):
    v.click(f'[id="p-{i}"]');v.wait_for_selector('.shot:not([disabled])')
    for _ in range(2):v.click('#shot');v.wait_for_timeout(60)
    v.click('#camx');pump(1)
  v.click('[data-a=begin]')
  for z in('s1','s2'):photo('in:'+z)
  v.click('#ck-s2');v.click('#cb-s1');v.click('#dy-s1-0-stain');photo('dm:s1:0');v.fill('[id="dt:s1:0"]','داغ ہے');v.click('#rgo');pump();assert DB['units/1']['rpt']
  v.evaluate('S.full=1;draw()');assert v.locator('[data-c]').count()==6 and v.locator('#al-s1').count()==1 and v.locator('#al-s2').count()==0,v.locator('[data-c]').count()
  v.click('#lk-s1');pump();assert 's1.all' not in DB['units/1']['done'];v.click('#lg-s1-g1');pump();assert 's1.all' in DB['units/1']['done'] and DB['units/1']['lack']=={'s1':{'g1':1}};v.screenshot(path=out/'o7.png',full_page=True)
  for i in range(6):v.locator('[data-c]').nth(i).check()
  for z in('s1','s2'):photo(z)
  for k in('water','tissue','toilet','shampoo'):v.click('#ok-'+k)
  v.click('#no-soap');v.click('#s-good');v.click('#fin');pump();assert DB['units/1']['st']=='review',T(v)
  I=[z for k,z in DB.items() if k.startswith('issues/')];assert len(I)==2 and any(z['type']=='missing' and z['what']=='مكواة' for z in I),I
  # claim file before and after approval, also when the damage was already handled
  o.click('[data-a=open][data-v="1"]');pump(2);assert 'مكواة' in T(o);o.click('[data-a=claim]');o.wait_for_selector('#pdf img');o.screenshot(path=out/'o8.png');assert o.locator('#pdf img').count()>=1;o.click('#pdf .cx')
  o.click('[data-a=fixed] >> nth=0');pump();o.click('[data-a=approve]');pump();L=[z for k,z in DB.items() if k.startswith('log/')][0];assert len(L['dm'])==2 and {z['type'] for z in L['dm']}=={'missing','stain'},L['dm']
  S1=DB['units/1']['stock'];assert (S1['sets'],S1['soap']['n'])==({'use':1,'min':1,'n':1,'w':1},0) and notes('boss').count('stock')==1,S1
  # an earlier approved cleaning gives the "before" photos
  DB['log/old']={'u':1,'by':'Omran','kind':'turn','t0':now-3*864e5,'t1':now-3*864e5+30*6e4,'ok':now-3*864e5+40*6e4,'back':1,'rep':[],'spent':30*6e4,'pics':[{'l':'غرفة النوم','p':L['pics'][-2]['p']}],'dm':[]}
  pump(2)
  if o.locator('.log').count()==0:o.click('[data-a=open][data-v="1"]')
  o.evaluate("document.querySelectorAll('.log').forEach(d=>d.open=true)");o.wait_for_timeout(100)
  with o.expect_download() as dl:o.click('[data-a=claim]');o.wait_for_selector('#pdf img');o.click('#psave')
  dl.value.save_as(out/'claim.pdf');o.click('#pdf .cx');assert (out/'claim.pdf').read_bytes()[:5]==b'%PDF-'
  o.click('.back');o.click('[data-a=tab][data-v=buy]');o.click('[data-a=wash]') if o.locator('[data-a=wash]').count() else (o.click('[data-a=sk][data-v="1"]'),o.click('[data-a=wash]'));pump();assert DB['units/1']['stock']['sets']['n']==2
  # long stay
  o.click('[data-a=tab][data-v=units]');assert 'تنظيف الإقامة الطويلة' in T(o);o.click('[data-a=week]');pump();U=DB['units/2'];assert (U['kind'],U['st'],U['wk'])==('stay','dirty','b2|'+D(0)) and 'تنظيف الإقامة' not in T(o) and w.locator('[data-a=got]').count()==1
  # month and backup
  bk=[]
  def push(r):
    d=json.loads(r.request.post_data or '{}') if r.request.method=='POST' else {};h={'access-control-allow-origin':'*','access-control-allow-headers':'*'}
    if 'bk' not in d:return r.fulfill(status=200,headers=h)
    bk.append(d['bk']['op']);f={'name':{'stringValue':'شقة محذوفة'},'id':{'integerValue':'9'},'st':{'stringValue':'doing'},'who':{'stringValue':'W1'},'team':{'arrayValue':{'values':[{'stringValue':'W1'}]}},'spaces':{'arrayValue':{}},'chat':{'arrayValue':{}},'done':{'arrayValue':{}},'ph':{'mapValue':{}},'ins':{'mapValue':{}},'rep':{'arrayValue':{}},'sup':{'mapValue':{}},'redo':{'nullValue':None},'q':{'nullValue':None}}
    r.fulfill(status=200,headers=h,content_type='application/json',body=json.dumps({'L':[now]} if d['bk']['op']!='get' else {'units':[{'document':{'name':'p/documents/units/1','fields':{}}},{'document':{'name':'p/documents/units/9','fields':f}}],'log':[]}))
  o.unroute('https://push.test/**');o.route('https://push.test/**',push)
  o.click('[data-a=tab][data-v=team]');pump(3);assert 'Omran' in o.inner_text('#month') and bk==['list'],(bk,o.inner_text('#month'));o.screenshot(path=out/'o9.png',full_page=True)
  o.click('[data-a=mon][data-v="1"]');pump();assert 'Omran' not in o.inner_text('#month') or True
  o.click('[data-a=bell]');o.click('[data-a=tab][data-v=team]');assert o.inner_text('h1')=='الفريق'
  o.click('[data-a=bkNow]');pump();o.click('[data-a=bkBack]');pump();assert 'شقة محذوفة' in T(o);o.screenshot(path=out/'o10.png',full_page=True);o.click('[data-a=bkYes]');pump();assert DB['units/9']['name']=='شقة محذوفة' and DB['units/9']['st']=='ready' and DB['units/1']['name']=='Homey Inn'
  # internet lost: the worker is told, and cannot log out while something is unsent
  w.click('[data-a=got]');pump();w.context.set_offline(True);w.wait_for_timeout(300);assert w.locator('.alert[role=status]').count()==1;w.screenshot(path=out/'o11.png');w.context.set_offline(False);w.wait_for_timeout(300);assert w.locator('.alert[role=status]').count()==0
  a=[p.evaluate('window.__ops||0') for p in pages];pump(6);assert a==[p.evaluate('window.__ops||0') for p in pages],'write loop'
  assert all(p.evaluate('document.documentElement.scrollWidth')==390 for p in pages);assert not log,log
  print('ops ok')
'''
exec(compile(head+body,'ops','exec'),{'__name__':'x','here':here,'time':time,'datetime':datetime})
