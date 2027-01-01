/* The real Firebase SDK, the real rules and a real browser profile: a cleaner loses the internet in the middle of the work, closes the app, opens it again, and nothing is lost.
   Run: npx firebase emulators:exec --only firestore,auth --project demo-tajheez "node test/offline.mjs" */
import {chromium} from 'playwright';import {mkdtempSync} from 'node:fs';import {tmpdir} from 'node:os';import {join} from 'node:path';import a from 'node:assert/strict';
import {P,FS,own,rings,net,srv,put,get,wait,shoot,account,unit,noisy} from './lab.mjs';
const uid=(await account(`0500000001.1@${P}.firebaseapp.com`,'123456')).localId;a.ok(uid);
await put('users/'+uid,{r:'work',name:'Rafiq',tel:'0500000001',st:'on',lang:'en',seen:Date.now(),bell:0});
const sp=[{id:'s1',type:'bed',name:null,off:[],more:[],things:[{id:'g0',k:'xpillow',q:2}]}];
await put('units/7',unit(7,'Unit 7',[uid],sp));
const dir=mkdtempSync(join(tmpdir(),'p-')),open=async off=>{const c=await chromium.launchPersistentContext(dir,{viewport:{width:390,height:844},permissions:['camera'],args:['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']});c.setDefaultTimeout(20000);if(off)await c.setOffline(true);await c.addInitScript(()=>localStorage.getItem('tajheez-guide')||localStorage.setItem('tajheez-guide','{"done":1}'));const p=c.pages()[0]||await c.newPage();noisy(p);await p.goto('http://localhost:5055/');return[c,p]};
let[c,p]=await open();await p.click('[data-a=page][data-v=tel]');await p.fill('#ftel','0500000001');await p.fill('#fpin','123456');await p.click('#login button.btn');await p.click('[data-a=got]');
a.ok(await wait(async()=>+(await get('units/7')).fields.ack.integerValue>0),'accepting reached the server through the real rules');
await p.evaluate(()=>navigator.serviceWorker.ready.then(()=>1));a.ok(await wait(()=>p.evaluate(async()=>(await(await caches.open('shell-1')).keys()).length>=10)),'the app is kept for offline use');
// the internet goes away in the middle of the entry report
net.down=true;await c.setOffline(true);await p.click('[data-a=begin]');await shoot(p,'in:s1');a.equal(await p.locator('.alert[role=status]').count(),1);await p.waitForTimeout(1500);
a.equal((await get('units/7')).fields.st.stringValue,'dirty','the server must not know yet');await c.close();
// the app was closed; it opens without internet, the photos are there, and the work goes on
[c,p]=await open(true);await p.click('[data-a=begin]');a.equal(await p.locator('[id="p-in:s1"] img').count(),2);await p.waitForFunction(()=>[...document.querySelectorAll('[id="p-in:s1"] img')].every(i=>i.src.startsWith('data:image/jpeg')&&i.naturalWidth>100));
await p.click('#rgo');await p.click('#sdone');await p.click('[data-a=full]');await shoot(p,'s1');await p.click('#al-s1');await p.waitForTimeout(1500);await c.close();
[c,p]=await open(true);await p.waitForSelector('[data-a=begin]');await p.waitForTimeout(3500);await p.click('[data-a=sets]');await p.click('[data-a=exit]');await p.waitForTimeout(500);a.equal(await p.locator('#icode').count(),0,'logging out is refused while something is not sent');
// the internet is back
net.down=false;await c.setOffline(false);
const ok=await wait(async()=>{const f=(await get('units/7')).fields;return f.st.stringValue==='doing'&&f.rpt.mapValue&&f.done.arrayValue.values?.some(x=>x.stringValue==='s1.all')}) /* the last thing done offline: saved changes arrive in order */;a.ok(ok,'work did not reach the server');
const f=(await get('units/7')).fields,ph=[...f.ins.mapValue.fields.s1.mapValue.fields.ph.arrayValue.values,...f.ph.mapValue.fields.s1.arrayValue.values].map(x=>x.stringValue.slice(3));a.equal(ph.length,4);
for(const id of ph)a.ok(await wait(async()=>(await get('photos/'+id)).fields?.d.stringValue.length>3000),'photo '+id);
a.ok(f.done.arrayValue.values.some(x=>x.stringValue==='s1.all'));a.ok(f.lack.mapValue.fields._t.mapValue.fields['1'],'the time of a step is kept in a field the rules allow');a.ok(await wait(()=>rings.some(r=>r.to==='boss')),'the supervisor gets the phone notice after the internet is back');
a.equal((await(await fetch(FS+'inbox/boss/items',{headers:own})).json()).documents.some(d=>d.fields.k.stringValue==='report'),true);
await c.close();srv.close();console.log('offline ok: 4 photos, report and list kept through two restarts');process.exit(0);
