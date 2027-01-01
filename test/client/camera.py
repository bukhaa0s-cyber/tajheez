"""The camera when the phone refuses it, going back with the phone's back button, taking photos while the server is slow, and the viewer."""
import re,pathlib,time,json
here=pathlib.Path(__file__).resolve().parent;src=(here/'walk.py').read_text()
i=src.index("  o,s,w,x=[go(dev())");head=src[:i].replace("pathlib.Path(__file__).resolve().parents[2]","here.parents[1]").replace("pathlib.Path(__file__).parent","here")
body='''
  now=int(time.time()*1000);w=dev();w.add_init_script("if(window.__deny??localStorage.deny)navigator.mediaDevices.getUserMedia=()=>Promise.reject(new Error('no'))");go(w)
  w.evaluate("window.__g={uid:'W1',email:'w@gmail.com',name:'W'}");w.click('[data-a=google]');pump(3);DB['users/W1'].update(st='on')
  sp=lambda i,t:{'id':i,'type':t,'name':None,'off':[],'more':[],'things':[]}
  DB['units/2']={'kind':'turn','gone':1,'bk':None,'nd':None,'dmg':None,'rep':[],'back':0,'late':[],'spent':0,'ins':{},'rpt':None,'done':[],'ph':{},'sup':{},'scent':None,'chat':[],'redo':None,'t0':0,'t1':0,'id':2,'name':'Waha','next':'','st':'dirty','spaces':[sp('s1','bed'),sp('s2','bath'),sp('s3','kitchen')],'team':['W1'],'q':None,'co':'13:00','ci':'17:00','who':'','see':['W1']}
  pump(4);w.click('[data-a=begin]');pump()
  w.click('[id="p-in:s1"]');w.wait_for_selector('.shot:not([disabled])');w.click('#shot');w.wait_for_timeout(500);w.go_back();w.wait_for_timeout(300)
  assert w.locator('#cam').count()==0 and w.evaluate('S.open')==2 and '1/5' in w.inner_text('[id="p-in:s1"]');assert w.evaluate("document.body.style.overflow")==''
  w.click('[id="p-in:s1"]');w.wait_for_selector('.shot:not([disabled])');w.click('#shot');w.keyboard.press('Escape');assert '2/5' in w.inner_text('[id="p-in:s1"]');pump(3);assert len(DB['units/2']['ins']['s1']['ph'])==2
  w.evaluate("localStorage.deny=1");go(w);pump(3);w.evaluate("act.open('2');draw()");w.click('[id="p-in:s2"]');w.wait_for_selector('#camf');w.screenshot(path=str(out/'cam-no.png'))
  for _ in range(3):w.set_input_files('#camf',P);w.wait_for_timeout(150)
  assert w.inner_text('.cn')=='3/5' and w.locator('#cam').count()==1;w.click('#camx');pump(3);assert len(DB['units/2']['ins']['s2']['ph'])==3
  # the task is taken away while the camera is open: the camera closes, nothing breaks
  w.click('[id="p-in:s3"]');w.wait_for_selector('#camf');u=DB.pop('units/2');pump(4);assert w.locator('#cam').count()==0
  DB['units/2']={**u,'rpt':{'t':now,'bad':0},'who':'W1'};o=go(dev());o.click('[data-a=google]');pump(3);o.evaluate("act.open('2');draw()");pump(4);o.wait_for_timeout(300);o.screenshot(path=str(out/'rep.png'),full_page=True)
  o.click('#rep .pcs >> nth=1');assert o.locator('#see .svw img').count()==3;o.click('#see .cx');o.wait_for_timeout(200);assert o.locator('#see').count()==0 and o.evaluate('S.open')==2
  assert not log,log;print('camera ok')
'''
exec(compile(head+body,'camera','exec'),{'__name__':'x','here':here,'time':time,'json':json})
