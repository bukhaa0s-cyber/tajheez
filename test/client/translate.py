"""Messages are translated on the reader's phone as they arrive: the original on top, the translation under it, nothing written back."""
import re,pathlib,time,json
here=pathlib.Path(__file__).resolve().parent;src=(here/'walk.py').read_text()
i=src.index("  o,s,w,x=[go(dev())");head=src[:i].replace("pathlib.Path(__file__).resolve().parents[2]","here.parents[1]").replace("pathlib.Path(__file__).parent","here")
body='''
  now=int(time.time()*1000);asked=[];down=[0]
  def tr(r):
    d=json.loads(r.request.post_data or '{}')
    if 'tr' not in d:return r.fulfill(status=200)
    asked.append(d['tr']);r.fulfill(status=503,body='{"t":null}') if down[0] else r.fulfill(status=200,body=json.dumps({'t':['<'+d['tr']['to']+'> '+t for t in d['tr']['texts']]}))
  def page():p=dev();p.unroute('https://push.test/**');p.route('https://push.test/**',tr);return go(p)
  o=page();o.click('[data-a=google]');pump(3);w=page();w.evaluate("window.__g={uid:'W1',email:'w@gmail.com',name:'W'}");w.click('[data-a=google]');pump(3);DB['users/W1'].update(st='on',lang='bn')
  DB['units/2']={'kind':'turn','gone':1,'bk':None,'nd':None,'dmg':None,'rep':[],'back':0,'late':[],'spent':0,'ins':{'s1':{'ph':None,'ok':'ok','dm':[]}},'rpt':{'t':now,'bad':0},'done':[],'ph':{},'sup':{},'scent':None,'chat':[],'redo':None,'t0':now,'t1':0,'id':2,'name':'Waha','next':'','st':'doing','spaces':[{'id':'s1','type':'bed','name':None,'off':[],'more':[{'id':'m1','n':{'txt':'سقي النباتات','from':'ar','tr':{},'st':{}}}],'things':[]}],'team':['W1'],'q':None,'co':'13:00','ci':'17:00','who':'W1','see':['W1']}
  pump(5);w.wait_for_timeout(400);w.evaluate("act.open('2');S.full=1;draw()");o.evaluate("act.open('2');draw()");assert '<bn> سقي النباتات' in T(w),T(w)
  w.fill('#draft','কল নষ্ট');w.click('[data-a=say]');pump(4);o.wait_for_timeout(500)
  say=o.locator('.say').last.inner_text();assert say.index('কল নষ্ট')<say.index('<ar> কল নষ্ট'),say;o.locator('#chat').screenshot(path=str(out/'tr.png'))
  o.fill('#draft','متى تخلص؟');o.click('[data-a=say]');pump(4);w.wait_for_timeout(500);assert '<bn> متى تخلص؟' in w.locator('.say').last.inner_text()
  assert all(not c['n']['tr'] and not c['n']['st'] for c in DB['units/2']['chat']),DB['units/2']['chat']
  k=len(asked);assert k==3,asked;go(o);pump(4);o.evaluate("act.open('2');draw()");assert '<ar> কল নষ্ট' in T(o) and len(asked)==k,'asked again'
  down[0]=1;w.fill('#draft','শেষ');w.click('[data-a=say]');pump(4);o.wait_for_timeout(400);assert o.locator('[data-a=retry]').count()==1 and 'শেষ' in T(o);k=len(asked);pump(6);assert len(asked)==k,'hammering'
  down[0]=0;o.click('[data-a=retry]');o.wait_for_timeout(500);assert '<ar> শেষ' in T(o);assert not log,log;print('translate ok',len(asked))
'''
exec(compile(head+body,'translate','exec'),{'__name__':'x','here':here,'time':time,'json':json})
