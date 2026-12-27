"""The main supervisor and a worker reopen the app after a while: the app must settle, not write forever."""
import re,pathlib
here=pathlib.Path(__file__).resolve().parent;src=(here/'walk.py').read_text()
i=src.index("  o,s,w,x=[go(dev())");head=src[:i].replace("pathlib.Path(__file__).resolve().parents[2]","here.parents[1]").replace("pathlib.Path(__file__).parent","here")
body='''
  o=go(dev());o.click('[data-a=google]');pump(3)
  w=go(dev());w.evaluate("window.__g={uid:'W1',email:'w@gmail.com',name:'W'}");w.click('[data-a=google]');pump(3);DB['users/W1']['st']='on';pump(3)
  DB['users/OWN']['seen']=1;DB['users/W1']['seen']=1;go(o);go(w);pump(4)
  a=[p.evaluate('window.__ops||0') for p in pages];pump(12);b2=[p.evaluate('window.__ops||0') for p in pages]
  assert a==b2 and max(b2)<=3,('write loop',a,b2)
  assert DB['users/OWN']['seen']>1 and DB['users/W1']['seen']>1
  # even with a bug, a page cannot use up the day's quota
  n0=o.evaluate('window.__ops');o.evaluate("let i=0;const t=setInterval(()=>{S.kindx=++i;me().bell=i;cloud.save();if(i>1500)clearInterval(t)},30)")
  pump(4);print('writes under load',o.evaluate('window.__ops')-n0)
  print('settled',a,b2)
'''
exec(compile(head+body,'loop','exec'),{'__name__':'x','here':here})
