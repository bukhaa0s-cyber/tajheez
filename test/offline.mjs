/* The real Firebase SDK, the real rules and a real browser profile: a cleaner loses the internet in the middle of the work, closes the app, opens it again, and nothing is lost.
   Run: npx firebase emulators:exec --only firestore,auth --project demo-tajheez "node test/offline.mjs" */
import {chromium} from 'playwright';import http from 'node:http';import {readFileSync,mkdtempSync,existsSync} from 'node:fs';import {tmpdir} from 'node:os';import {join,extname} from 'node:path';import a from 'node:assert/strict';
const P='demo-tajheez',FS=`http://127.0.0.1:8080/v1/projects/${P}/databases/(default)/documents/`,AU='http://127.0.0.1:9099/identitytoolkit.googleapis.com/v1/accounts:signUp?key=x',own={authorization:'Bearer owner','content-type':'application/json'};
let down=false;const rings=[],mime={'.html':'text/html','.js':'text/javascript','.webmanifest':'application/json','.png':'image/png','.mp3':'audio/mpeg'};
const srv=http.createServer((q,r)=>{if(down)return q.socket.destroy();const p=new URL(q.url,'http://x').pathname;if(p==='/push'){let b='';q.on('data',x=>b+=x).on('end',()=>{rings.push(JSON.parse(b));r.end()});return}
 if(p==='/config.js'){r.setHeader('content-type','text/javascript');return r.end(`const FIREBASE_CONFIG={apiKey:'x',projectId:'${P}'},VAPID_KEY='',PUSH_URL='/push',OWNER_EMAIL='o@x';{const f=firebase.initializeApp;firebase.initializeApp=(c,n)=>{const x=f.call(firebase,c,n);x.auth().useEmulator('http://127.0.0.1:9099',{disableWarnings:true});if(!n)x.firestore().useEmulator('127.0.0.1',8080);return x}}`)}
 const f='public'+(p==='/'?'/index.html':p);if(!existsSync(f)){r.statusCode=404;return r.end()}r.setHeader('content-type',mime[extname(f)]||'text/plain');r.end(readFileSync(f))}).listen(5055);
const enc=v=>v===null?{nullValue:null}:typeof v==='number'?{integerValue:String(v)}:typeof v==='string'?{stringValue:v}:Array.isArray(v)?{arrayValue:{values:v.map(enc)}}:{mapValue:{fields:Object.fromEntries(Object.entries(v).map(([k,x])=>[k,enc(x)]))}};
const put=async(p,d)=>a.equal((await fetch(FS+p,{method:'PATCH',headers:own,body:JSON.stringify(enc(d).mapValue)})).status,200,p),get=async p=>(await fetch(FS+p,{headers:own})).json();
const uid=(await(await fetch(AU,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({email:`0500000001.1@${P}.firebaseapp.com`,password:'123456',returnSecureToken:true})})).json()).localId;a.ok(uid);
await put('users/'+uid,{r:'work',name:'Rafiq',tel:'0500000001',st:'on',lang:'en',seen:Date.now(),bell:0});
const sp=[{id:'s1',type:'bed',name:null,off:[],more:[],things:[{id:'g0',k:'xpillow',q:2}]}];
await put('units/7',{id:7,name:'Unit 7',kind:'turn',gone:1,bk:null,nd:null,dmg:null,rep:[],back:0,late:[],spent:0,ins:{},rpt:null,done:[],ph:{},sup:{},scent:null,chat:[],redo:null,t0:0,t1:0,next:'',st:'dirty',spaces:sp,team:[uid],who:'',see:[uid],ack:0,sent:Date.now(),lack:{},up:'',dmk:[]});
const dir=mkdtempSync(join(tmpdir(),'p-')),open=async off=>{const c=await chromium.launchPersistentContext(dir,{viewport:{width:390,height:844},permissions:['camera'],args:['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream']});c.setDefaultTimeout(20000);if(off)await c.setOffline(true);const p=c.pages()[0]||await c.newPage();p.on('pageerror',e=>console.log('page error',e.message));p.on('console',m=>/error/.test(m.type())&&console.log('console',m.text().slice(0,300)));await p.goto('http://localhost:5055/');return[c,p]};
const shoot=async(p,id)=>{await p.click(`[id="p-${id}"]`);await p.waitForSelector('.shot:not([disabled])');for(let i=0;i<2;i++){await p.click('#shot');await p.waitForTimeout(150)}await p.click('#camx')};
const wait=async(f,ms=30000)=>{for(const t=Date.now();Date.now()-t<ms;await new Promise(r=>setTimeout(r,400)))if(await f())return true;return false};
let[c,p]=await open();await p.fill('#ftel','0500000001');await p.fill('#fpin','123456');await p.click('#login button.btn');await p.click('[data-a=got]');
a.ok(await wait(async()=>+(await get('units/7')).fields.ack.integerValue>0),'accepting reached the server through the real rules');
await p.evaluate(()=>navigator.serviceWorker.ready.then(()=>1));a.ok(await wait(()=>p.evaluate(async()=>(await(await caches.open('shell-1')).keys()).length>=10)),'the app is kept for offline use');
// the internet goes away in the middle of the entry report
down=true;await c.setOffline(true);await p.click('[data-a=begin]');await shoot(p,'in:s1');await p.click('#ck-s1');a.equal(await p.locator('.alert[role=status]').count(),1);await p.waitForTimeout(1500);
a.equal((await get('units/7')).fields.st.stringValue,'dirty','the server must not know yet');await c.close();
// the app was closed; it opens without internet, the photos are there, and the work goes on
[c,p]=await open(true);await p.click('[data-a=begin]');a.equal(await p.locator('[id="p-in:s1"] img').count(),2);await p.waitForFunction(()=>[...document.querySelectorAll('[id="p-in:s1"] img')].every(i=>i.src.startsWith('data:image/jpeg')&&i.naturalWidth>100));
await p.click('#rgo');await p.click('[data-a=full]');await shoot(p,'s1');await p.click('#al-s1');await p.waitForTimeout(1500);await c.close();
[c,p]=await open(true);await p.waitForSelector('[data-a=begin]');await p.waitForTimeout(3500);await p.locator('.top .acts button').last().click();await p.waitForTimeout(500);a.equal(await p.locator('#login').count(),0,'logging out is refused while something is not sent');
// the internet is back
down=false;await c.setOffline(false);
const ok=await wait(async()=>{const f=(await get('units/7')).fields;return f.st.stringValue==='doing'&&f.rpt.mapValue&&f.done.arrayValue.values?.some(x=>x.stringValue==='s1.all')}) /* the last thing done offline: saved changes arrive in order */;a.ok(ok,'work did not reach the server');
const f=(await get('units/7')).fields,ph=[...f.ins.mapValue.fields.s1.mapValue.fields.ph.arrayValue.values,...f.ph.mapValue.fields.s1.arrayValue.values].map(x=>x.stringValue.slice(3));a.equal(ph.length,4);
for(const id of ph)a.ok(await wait(async()=>(await get('photos/'+id)).fields?.d.stringValue.length>3000),'photo '+id);
a.ok(f.done.arrayValue.values.some(x=>x.stringValue==='s1.all'));a.ok(await wait(()=>rings.some(r=>r.to==='boss')),'the supervisor gets the phone notice after the internet is back');
a.equal((await(await fetch(FS+'inbox/boss/items',{headers:own})).json()).documents.some(d=>d.fields.k.stringValue==='report'),true);
await c.close();srv.close();console.log('offline ok: 4 photos, report and list kept through two restarts');process.exit(0);
