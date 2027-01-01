/* The personal link with the real Firebase SDK and the real rules: it signs in once, its password is gone after that, an unused one ends in time, and a new one moves the same person to a new phone.
   Run: npx firebase emulators:exec --only firestore,auth --project demo-tajheez "node test/invite.mjs" */
import {chromium} from 'playwright';import a from 'node:assert/strict';
import {P,FS,own,srv,put,get,set1,wait,account,unit,noisy} from './lab.mjs';
const UA='Mozilla/5.0 (Linux; Android 14; SM-A155F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Mobile Safari/537.36',b=await chromium.launch(),sp=[{id:'s1',type:'bed',name:null,off:[],more:[],things:[]}];
const phone=async(url,known)=>{const c=await b.newContext({viewport:{width:390,height:844},userAgent:UA});c.setDefaultTimeout(20000);if(known)await c.addInitScript(()=>localStorage.setItem('tajheez-guide','{"done":1}'));const p=await c.newPage();noisy(p);await p.goto('http://localhost:5055/'+url);return p};
const enter=async p=>{await p.click('#g-gN');await p.click('#g-gN');await p.click('#g-codeGo')},refused=p=>p.waitForFunction(()=>document.getElementById('icode')&&document.getElementById('app').innerText.includes(T.en.iBad)&&!S.me);
const login=(c,how='signInWithPassword')=>account(`i${c}.inv@${P}.firebaseapp.com`,c+'#inv',how),n=async(p,k)=>+((await get(p)).fields[k].integerValue||0);
const S=(await account(`0500000002.1@${P}.firebaseapp.com`,'654321')).localId;await put('users/'+S,{r:'sup',name:'Salem',tel:'0500000002',st:'on',lang:'ar',seen:Date.now(),bell:0});
const s=await phone('',1);await s.click('[data-a=page][data-v=tel]');await s.fill('#ftel','0500000002');await s.fill('#fpin','654321');await s.click('#login button.btn');await s.click('.nav [data-v=more]');await s.click('.rows [data-v=team]');
const made=async name=>{await s.waitForFunction(n=>shown?.msg?.includes(n)&&!TRY.iv,name);return s.evaluate(()=>[/#i=(\d{8})/.exec(shown.msg)[1],shown.id])},invite=async name=>{await s.click('[data-a=nf]');await s.fill('#fname',name);await s.click('#a-en');await s.click('#addsup button.btn');return made(name)};
// the first entry, through the guide
const[c1,w1]=await invite('Meharb');await put('units/1',unit(1,'Waha Grand',[w1],sp));const w=await phone(`#i=${c1}&l=en`);a.equal(await n('users/'+w1,'seen'),0,'opening the link uses nothing up');await enter(w);
a.ok(await wait(async()=>await n('users/'+w1,'seen')>0),'the first entry reached the server');a.ok(await wait(async()=>!!(await login(c1)).error),'the link works once');
a.ok(await wait(async()=>((await(await fetch(FS+'inbox/boss/items',{headers:own})).json()).documents||[]).some(d=>d.fields.k.stringValue==='in'&&d.fields.n.stringValue==='Meharb')),'the supervisor is told');
await w.click('[data-a=gOff]');await w.click('[data-a=got]');a.ok(await wait(async()=>await n('units/1','ack')>0),'the new worker takes the task through the real rules');
await w.reload();await w.click('[data-a=gOff]');await w.waitForSelector('[data-a=begin]');
const x=await phone(`#i=${c1}&l=en`);await enter(x);await refused(x);
// not used in time: the server itself refuses it, and the supervisor's app closes the account
const[c2,w2]=await invite('Late');await put('units/2',unit(2,'Homey Inn',[w2],sp));const k=await login(c2);a.ok(k.idToken);const read=()=>fetch(FS+'units/2',{headers:{authorization:'Bearer '+k.idToken}}).then(r=>r.status);a.equal(await read(),200,'valid until its time');
await set1('users/'+w2,'inv',Date.now()-1000);a.equal(await read(),403,'the rules refuse a late invitation');a.ok(await wait(async()=>(await get('users/'+w2)).fields.st.stringValue==='off'),'closed by itself');const y=await phone(`#i=${c2}&l=en`);await enter(y);await refused(y);
// the same worker on a new phone: the task follows, the old phone is signed out, and the old phone can also take the new link
await s.click(`[data-a=ask][data-v="inv:${w1}"]`);await s.evaluate(()=>{shown=null});await s.click(`[data-a=inv][data-v="${w1}"]`);const[c3,w3]=await made('Meharb');a.notEqual(w3,w1);
const u=(await get('units/1')).fields;a.equal(u.who.stringValue,w3);a.deepEqual(u.team.arrayValue.values,[{stringValue:w3}]);await w.waitForSelector('[data-a=exit]');a.ok(!(await w.innerText('#app')).includes('Waha Grand'));
await w.goto('about:blank');await w.goto(`http://localhost:5055/#i=${c3}&l=en`);await enter(w);a.ok(await wait(async()=>await n('users/'+w3,'seen')>0));await w.click('[data-a=gOff]');await w.waitForSelector('[data-a=begin]');
// the main supervisor deletes a person and a unit, through the same rules
const o=await phone('',1),O=await o.evaluate(()=>firebase.auth().signInWithCredential(firebase.auth.GoogleAuthProvider.credential(JSON.stringify({sub:'o1',email:'bukhaa0s@gmail.com',email_verified:true}))).then(r=>r.user.uid));a.ok(await wait(async()=>!!(await get('users/'+O)).fields));await put('users/'+O,{r:'owner',name:'Main',tel:'bukhaa0s@gmail.com',st:'on',lang:'ar',seen:Date.now(),bell:0});
const gone=async p=>(await get(p)).error?.code===404;await o.click('.nav [data-v=more]');await o.click('.rows [data-v=team]');await o.click(`[data-a=ask][data-v="del:${w3}"]`);await o.click(`[data-a=delP][data-v="${w3}"]`);a.ok(await wait(()=>gone('users/'+w3)),'the person is deleted');await w.waitForSelector('#icode');a.ok(await wait(async()=>(await get('units/1')).fields.who.stringValue===''));
await o.click('.nav [data-v=flats]');await o.click('[data-a=open][data-v="1"]');await o.click('[data-a=askS][data-v=unit]');await o.click('[data-a=delU]');a.ok(await wait(()=>gone('units/1')),'the unit is deleted');
await b.close();srv.close();console.log('invite ok: once, in time, and on a new phone');process.exit(0);
