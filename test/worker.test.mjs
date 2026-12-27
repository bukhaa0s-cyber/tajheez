import {test} from 'node:test';import a from 'node:assert/strict';import {generateKeyPairSync} from 'node:crypto';
import {readFileSync,writeFileSync,mkdtempSync} from 'node:fs';import {tmpdir} from 'node:os';import {join} from 'node:path';
const f=join(mkdtempSync(join(tmpdir(),'w-')),'w.mjs');writeFileSync(f,readFileSync(new URL('../worker/worker.js',import.meta.url)));const W=await import(f);
const {privateKey}=generateKeyPairSync('rsa',{modulusLength:2048,privateKeyEncoding:{type:'pkcs8',format:'pem'},publicKeyEncoding:{type:'spki',format:'pem'}});
const env={API_KEY:'k',SITE:'https://x',QISMA:'Q',SERVICE_ACCOUNT:JSON.stringify({project_id:'p',client_email:'a@b',private_key:privateKey})};
const s=v=>({stringValue:v}),root='projects/p/databases/(default)/documents/';
const user=(id,r,st,lang,...t)=>({name:root+'users/'+id,fields:{r:s(r),st:s(st),lang:s(lang),tok:{arrayValue:{values:t.map(s)}}}});
const NOW=1798400000000;let Q,qv='v1',qreads=[],docs,sent,writes,race;const reset=()=>{sent=[];writes=[];race=0;docs={'users/o':user('o','owner','on','ar','T1','DEAD'),'users/s':user('s','sup','off','ar','T2'),'users/w':user('w','work','on','bn','T3'),'users/z':user('z','work','off','ur','T4'),
 'inbox/boss/items/1':{name:root+'inbox/boss/items/1',updateTime:'u',fields:{k:s('report'),n:s('شقة 5'),t:{integerValue:String(Date.now())}}},'inbox/w/items/2':{name:root+'inbox/w/items/2',updateTime:'u',fields:{k:s('nNew'),n:s('A'),t:{integerValue:String(Date.now())}}},'inbox/boss/items/3':{name:'x',updateTime:'u',fields:{k:s('report'),t:{integerValue:'1000'}}}}};
globalThis.fetch=async(u,o={})=>{const j=(b,st=200)=>new Response(JSON.stringify(b),{status:st});
 if(u.includes('oauth2'))return j({access_token:'t'});if(u.includes('identitytoolkit')){const t=JSON.parse(o.body).idToken;return t.startsWith('id-')?j({users:[{localId:t.slice(3)}]}):j({},400)}
 if(u.includes('fcm.')){const m=JSON.parse(o.body).message;sent.push(m);return j({},m.token==='DEAD'?404:200)}
 if(u.endsWith(':commit')){if(race)return j({},409);const w=JSON.parse(o.body).writes;for(const x of w)if(x.update&&x.currentDocument?.exists===false&&docs[x.update.name.split('/documents/')[1]])return j({},409);for(const x of w)if(x.update&&!x.updateMask)docs[x.update.name.split('/documents/')[1]]={name:x.update.name,updateTime:'u',fields:x.update.fields};writes.push(...w);return j({})}
 if(u.endsWith(':runQuery')){const q=JSON.parse(o.body).structuredQuery;if(q.from[0].collectionId==='photos'){a.equal(q.where.fieldFilter.op,'LESS_THAN');return j([{document:{name:'ph1'}},{document:{name:'ph2'}}])}
  if(q.from[0].collectionId==='units')return j(Object.entries(docs).filter(([k])=>k.startsWith('units/')).map(([,document])=>({document})));
  if(q.from[0].collectionId==='items'){a.equal(q.where.fieldFilter.value.integerValue,String(NOW-432e5));const k=u.split('/documents/')[1].split(':')[0];return j(k==='inbox/w'?[{document:{name:'old-w'}}]:k==='inbox/boss'?[{document:{name:'old-b'}}]:[])}
  if(!q.where)return j(Object.keys(docs).filter(k=>k.startsWith('users/')).map(k=>({document:{name:root+k}})));
  const roles=q.where.fieldFilter.value.arrayValue.values.map(x=>x.stringValue);return j(Object.entries(docs).filter(([k,d])=>k.startsWith('users/')&&roles.includes(d.fields.r.stringValue)).map(([,document])=>({document})))}
 if(u.includes('projects/Q/')){qreads.push(u);return j({updateTime:qv,fields:u.includes('mask')?{}:{json:s(JSON.stringify(Q))}})}
 const p=u.split('/documents/')[1];return docs[p]?j(docs[p]):j({},404)};
test('report reaches active bosses only, dead phones are dropped',async()=>{reset();a.equal(await W.notify(env,'id-w','boss','1'),200);a.deepEqual(sent.map(m=>m.token).sort(),['DEAD','T1']);a.equal(sent[0].data.title,'وصل تقرير الدخول');a.equal(sent[0].data.body,'شقة 5');a.equal(sent[0].data.id,'1');a.deepEqual(writes.at(-1).transform.fieldTransforms[0].removeAllFromArray.values,[s('DEAD')])});
test('worker gets own language',async()=>{reset();await W.notify(env,'id-o','w','2');a.equal(sent[0].token,'T3');a.equal(sent[0].data.title,'নতুন পরিষ্কারের কাজ')});
test('strangers, stopped accounts, old and double notices send nothing',async()=>{reset();a.equal(await W.notify(env,'bad','boss','1'),401);a.equal(await W.notify(env,'id-z','boss','1'),403);a.equal(await W.notify(env,'id-q','boss','1'),403);a.equal(await W.notify(env,'id-w','boss','3'),200);a.equal(await W.notify(env,'id-w','../x','1'),400);race=1;await W.notify(env,'id-w','boss','1');a.equal(sent.length,0)});
test('old photos and old notices are deleted',async()=>{reset();a.equal(await W.clean(env,NOW),2);a.deepEqual(writes.map(x=>x.delete),['ph1','ph2','old-b','old-w'])});
const B=(id,unitId,checkin,checkout,o={})=>({id,unitId,checkin,checkout,platform:'Booking',status:'مُحصّل',gross:999,notes:'Guest Name',...o}),i=v=>({integerValue:String(v)});
const at=t=>Date.parse('2026-12-28T'+t+':00+03:00');
test('bookings: extensions join, cancelled and other units stay out, no prices or names copied',()=>{const r=W.pick({units:[{id:'w',name:'Waha Grand'},{id:'x',name:'old',archived:true}],bookings:[B('1','w','2026-12-26','2026-12-28'),B('2','w','2026-12-28','2026-12-30',{platform:'تمديد'}),B('3','w','2026-12-30','2026-12-31',{status:'ملغي'}),B('4','x','2026-12-26','2026-12-29'),B('5','w','2026-12-20','2026-12-22'),B('6','w','2026-12-28','2026-12-29',{platform:'تعويض'})]},at('10:00'));
 a.deepEqual(r,{units:[{id:'w',name:'Waha Grand'}],list:[{id:'1',u:'w',in:'2026-12-26',out:'2026-12-30',p:'Booking'}]})});
test('sync, new booking notice, checkout reminder once and again after an hour',async()=>{reset();qreads=[];Q={units:[{id:'w',name:'Waha Grand'}],bookings:[B('1','w','2026-12-26','2026-12-28')]};docs['units/7']={name:root+'units/7',fields:{name:s('واحة'),q:s('w'),co:s('12:00'),st:s('ready'),gone:i(1)}};
 await W.tick(env,at('10:00'));a.equal(docs['qisma/now'].fields.list.arrayValue.values.length,1);a.equal(sent.length,0);
 qreads=[];await W.tick(env,at('10:05'));a.equal(qreads.length,1);a.equal(sent.length,0);
 Q.bookings.push(B('2','w','2026-12-30','2027-01-02'));qv='v2';await W.tick(env,at('10:10'));a.equal(sent[0].data.title,'حجز جديد من قسمة');a.match(sent[0].data.body,/Waha Grand/);
 sent=[];await W.tick(env,at('12:00'));await W.tick(env,at('12:05'));a.equal(sent.filter(m=>m.token==='T1').length,1);a.equal(sent[0].data.title,'عدّى وقت خروج الضيف، هل خرج؟');
 await W.tick(env,at('13:05'));await W.tick(env,at('13:10'));a.equal(sent.filter(m=>m.token==='T1').length,2);
 a.ok(!JSON.stringify(docs['qisma/now']).match(/Guest Name|999/))});
test('no reminder once the guest is marked out',async()=>{docs['outs/1']={fields:{}};for(const k in docs)if(k.startsWith('remind/'))delete docs[k];sent=[];await W.tick(env,at('12:30'));a.equal(sent.length,0)});
test('big Qisma file stays quick',()=>{const q={units:[{id:'w',name:'W'}],bookings:Array.from({length:3000},(_,n)=>B('b'+n,'w','2026-01-01','2026-01-02'))},t=JSON.stringify(q);W.pick(JSON.parse(t),at('10:00'));const s0=performance.now();for(let k=0;k<20;k++)W.pick(JSON.parse(t),at('10:00'));console.log('ms',(performance.now()-s0)/20,t.length)});
test('changed and cancelled bookings, late unit warning, heartbeat',async()=>{reset();for(const k in docs)if(/^(qisma|remind|outs)/.test(k))delete docs[k];qv='x1';Q={units:[{id:'w',name:'Waha Grand'}],bookings:[B('1','w','2026-12-28','2026-12-30'),B('2','w','2027-01-05','2027-01-07')]};docs['units/7']={name:root+'units/7',fields:{name:s('واحة'),q:s('w'),co:s('12:00'),ci:s('16:00'),st:s('doing'),gone:i(1)}};
 await W.tick(env,at('10:00'));a.equal(sent.length,0);await W.tick(env,at('10:05'));a.equal(writes.at(-1).updateMask.fieldPaths[0],'ok');
 Q.bookings=[B('1','w','2026-12-28','2026-12-31')];qv='x2';await W.tick(env,at('10:10'));a.deepEqual([...new Set(sent.map(m=>m.data.title))],['تغيّر موعد حجز في قسمة','انلغى حجز من قسمة']);a.match(sent[0].data.body,/كان 28 ديسمبر إلى 30 ديسمبر/);
 sent=[];await W.tick(env,at('14:30'));a.equal(sent[0].data.title,'الضيف قرب يدخل والشقة ما جهزت');sent=[];await W.tick(env,at('14:35'));a.equal(sent.length,0);docs['units/7'].fields.st=s('ready');await W.tick(env,at('16:00'));a.equal(sent.length,0)});
