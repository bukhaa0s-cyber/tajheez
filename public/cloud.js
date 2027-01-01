/* Links the screens in index.html to Firebase. The screens change S; this file sends what changed and brings in what others changed. */
const EMPTY={v:2,show:0,ed:null,nx:'16:00',users:[],me:null,page:'in',f:{name:'',tel:'',lang:'ar'},to:null,role:'boss',lang:'ar',open:null,bell:0,tab:'units',msg:'',draft:'',kind:'turn',bk:{at:0,units:[],list:[]},outs:[],inv:[],log:[],rj:[],rjNote:'',iss:{type:'',ph:null,txt:''},units:[],issues:[],low:[],plan:[],mine:null,inbox:{boss:[],work:[]}};
Object.assign(T.ar,{gIn:'الدخول بحساب Google',pushOn:'فعّل الإشعارات عشان توصلك المهام والتقارير والتطبيق مقفول.',pushIos:'عشان توصلك الإشعارات على الآيفون: افتح الصفحة في Safari، اضغط زر المشاركة، ثم "إضافة إلى الشاشة الرئيسية"، وافتح التطبيق من هناك.',pushNo:'الإشعارات مقفولة لهذا التطبيق. افتحها من إعدادات الجوال.',eMany:'محاولات كثيرة. انتظر دقائق وحاول مرة ثانية.',eNet:'ما فيه اتصال بالإنترنت.',eBad:'صار خطأ. حاول مرة ثانية.',askN:'تفعيل إشعارات الجوال',sndT:'صوت الإشعارات',sndP:'يشتغل لما يكون التطبيق مفتوح.',sndGo:'اسمع النغمة',sndA:'أندرويد والتطبيق مقفول: احفظ النغمة، ثم اضغط مطوّلاً على أيقونة التطبيق › معلومات التطبيق › الإشعارات، واخترها كصوت.',sndI:'آيفون والتطبيق مقفول: أبل ما تسمح لتطبيقات الويب بنغمة خاصة.',sndD:'احفظ النغمة'});
Object.assign(T.en,{gIn:'Continue with Google',pushOn:'Turn on notifications so tasks reach you when the app is closed.',pushIos:'To get notifications on iPhone: open this page in Safari, tap Share, then "Add to Home Screen", and open the app from there.',pushNo:'Notifications are blocked for this app. Turn them on in your phone settings.',eMany:'Too many tries. Wait a few minutes.',eNet:'No internet connection.',eBad:'Something went wrong. Try again.',askN:'Turn on phone notifications',sndT:'Notification sound',sndP:'Plays while the app is open.',sndGo:'Play the sound',sndA:'Android, app closed: save the ringtone, then hold the app icon › App info › Notifications, and choose it as the sound.',sndI:'iPhone, app closed: Apple does not let web apps use their own sound.',sndD:'Save the ringtone'});
Object.assign(T.ur,{gIn:'Google سے داخل ہوں',pushOn:'اطلاعات آن کریں تاکہ ایپ بند ہونے پر بھی کام کی خبر ملے۔',pushIos:'آئی فون پر اطلاعات کے لیے: یہ صفحہ Safari میں کھولیں، Share دبائیں، پھر "Add to Home Screen"، اور ایپ وہیں سے کھولیں۔',pushNo:'اس ایپ کی اطلاعات بند ہیں۔ فون کی سیٹنگز سے آن کریں۔',eMany:'بہت زیادہ کوششیں۔ چند منٹ بعد کوشش کریں۔',eNet:'انٹرنیٹ نہیں ہے۔',eBad:'کچھ غلط ہوا۔ دوبارہ کوشش کریں۔',askN:'فون کی اطلاعات آن کریں',sndT:'اطلاع کی آواز',sndP:'ایپ کھلی ہو تو یہ آواز بجتی ہے۔',sndGo:'آواز سنیں',sndA:'اینڈرائیڈ، ایپ بند ہو: رنگ ٹون محفوظ کریں، پھر ایپ آئیکن دبا کر رکھیں، App info، Notifications میں جا کر اسے آواز کے طور پر چنیں۔',sndI:'آئی فون، ایپ بند ہو: Apple ویب ایپس کو اپنی آواز کی اجازت نہیں دیتا۔',sndD:'رنگ ٹون محفوظ کریں'});
Object.assign(T.bn,{gIn:'Google দিয়ে লগ ইন',pushOn:'অ্যাপ বন্ধ থাকলেও কাজের খবর পেতে নোটিফিকেশন চালু করুন।',pushIos:'আইফোনে নোটিফিকেশন পেতে: পেজটি Safari-তে খুলুন, Share চাপুন, তারপর "Add to Home Screen", এবং সেখান থেকে অ্যাপ খুলুন।',pushNo:'এই অ্যাপের নোটিফিকেশন বন্ধ আছে। ফোনের সেটিংস থেকে চালু করুন।',eMany:'অনেকবার চেষ্টা হয়েছে। কয়েক মিনিট অপেক্ষা করুন।',eNet:'ইন্টারনেট সংযোগ নেই।',eBad:'সমস্যা হয়েছে। আবার চেষ্টা করুন।',askN:'ফোনের নোটিফিকেশন চালু করুন',sndT:'নোটিফিকেশনের শব্দ',sndP:'অ্যাপ খোলা থাকলে এই শব্দ বাজে।',sndGo:'শব্দ শুনুন',sndA:'অ্যান্ড্রয়েড, অ্যাপ বন্ধ থাকলে: রিংটোন সেভ করুন, তারপর অ্যাপ আইকন চেপে ধরে App info › Notifications থেকে এটি শব্দ হিসেবে বেছে নিন।',sndI:'আইফোন, অ্যাপ বন্ধ থাকলে: Apple ওয়েব অ্যাপকে নিজের শব্দ ব্যবহার করতে দেয় না।',sndD:'রিংটোন সেভ করুন'});
S=JSON.parse(JSON.stringify(EMPTY));

const cloud=(()=>{
 let db,auth,uid=null,subs=[],base={},sent=[],timer=0,ready=false,pending=null,since=Date.now();
 const c={boot:true},photo={},asked={};
 const rid=()=>db.collection('x').doc().id,js=o=>JSON.stringify(o),boss=()=>S.role==='boss';
 const code=e=>({'auth/too-many-requests':'eMany','auth/network-request-failed':'eNet','unavailable':'eNet','auth/email-already-in-use':'eUsed','auth/invalid-credential':'eWrong','auth/wrong-password':'eWrong','auth/user-not-found':'eWrong','auth/invalid-login-credentials':'eWrong'})[e&&e.code]||'eBad';
 /* staff sign in with a phone number and a 6-digit code; Firebase needs an email shape, so the number becomes one */
 const mail=(tel,v)=>`${tel}.${v}@${FIREBASE_CONFIG.projectId}.firebaseapp.com`;
 const version=async tel=>{const d=await db.doc('logins/'+tel).get();return d.exists?d.data().v:1};

 /* ---- photos: one document each, loaded only when shown ---- */
 const GONE='data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 120"><rect width="160" height="120" fill="#DAD6CB"/><text x="80" y="64" font-size="12" text-anchor="middle" fill="#151716">انحذفت بعد 3 شهور</text></svg>');
 c.img=p=>{if(!String(p).startsWith('ph:'))return p;const id=p.slice(3);if(photo[id])return photo[id];if(!id.startsWith('ref')&&Date.now()-parseInt(id.split('_')[0],36)>90*864e5)return GONE;
  if(!asked[id]){asked[id]=1;db.doc('photos/'+id).get().then(d=>{if(d.exists&&/^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(d.data().d)){photo[id]=d.data().d;paint()}else setTimeout(()=>{asked[id]=0;paint()},5000)}).catch(()=>{asked[id]=0})}
  return 'data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw=='};
 /* one photo for the claim file: from this phone, or from the server */
 c.full=async p=>{if(!String(p).startsWith('ph:'))return p;const id=p.slice(3);if(photo[id])return photo[id];try{const d=await db.doc('photos/'+id).get();if(d.exists&&/^data:(image\/jpeg|audio\/(mp4|webm|ogg|mpeg));base64,/.test(d.data().d))return photo[id]=d.data().d}catch(e){}return null};
 /* Firestore keeps what was not sent yet on the phone, also after the app is closed; this only counts it, so nobody logs out too early */
 let out=0,since0=0,held=false;const track=p=>{if(!out++)since0=Date.now(),setTimeout(paint,6100);return p.finally(()=>{out--;if(!out)paint()})},pending0=()=>out>0||held;
 c.net=l=>{const off=navigator.onLine===false,slow=held||out>0&&Date.now()-since0>6e3;return off?`<p class="alert" role="status">${T[l].offl}</p>`:slow?`<p class="alert" role="status">${T[l].offW}</p>`:''};
 /* phone notices still to be sent: they wait here until the saved notice has reached the server */
 const RK='tajheez-ring',rq=()=>{try{return JSON.parse(localStorage.getItem(RK))||[]}catch(e){return[]}},rset=f=>{try{localStorage.setItem(RK,JSON.stringify(f(rq()).slice(-40)))}catch(e){}};
 const settle=()=>{if(!db.waitForPendingWrites||!ready)return;const u=uid;let quick=0;const t=setTimeout(()=>{if(!quick){held=true;paint()}},2500);db.waitForPendingWrites().then(()=>{quick=1;clearTimeout(t);if(held){held=false;paint()}if(u===uid)rq().filter(x=>x[2]===u&&Date.now()-x[3]>4000).forEach(x=>ring(x[0],x[1]))}).catch(()=>{clearTimeout(t);held=false})};
 addEventListener('online',()=>{paint();settle()});addEventListener('offline',()=>paint());
 /* a reference photo (how the place should look) is not evidence: its date is set far ahead, so the 3-month cleaning leaves it */
 const FAR=4102444800000;
 const store=(o,unit,w,ref)=>{for(const k in o){const v=o[k];if(typeof v==='string'&&/^data:(image|audio)/.test(v)){const id=(ref?'ref':'')+Date.now().toString(36)+'_'+rid();photo[id]=v;asked[id]=1;w.set(db.doc('photos/'+id),{d:v,u:unit,by:uid,t:ref?FAR:Date.now()});o[k]='ph:'+id}else if(v&&typeof v==='object')store(v,unit,w,ref)}};

 /* ---- outgoing: compare with what the server last had, send only the changed fields ---- */
 const clean=(kind,o)=>{const d=JSON.parse(js(o));delete d._id;if(kind==='units'){d.see=d.who?[d.who]:boss()?o.team||[]:o.see||[];d.who=d.who||''}if(kind==='users')delete d.id;return d};
 function current(){
  const L=S.units.map(u=>['units','units/'+u.id,u]);
  const add=(kind,list,path)=>list.forEach(o=>{if(boss()||!o._id)L.push([kind,path(o),o])});
  add('issues',S.issues,o=>'issues/'+(o._id??=rid()));
  if(boss()){add('log',S.log,o=>'log/'+(o._id??=rid()));add('outs',S.outs,o=>'outs/'+o.id);add('low',S.low,o=>`low/${o.u}_${o.k}`);S.users.forEach(u=>L.push(['users','users/'+u.id,u]))}
  else if(me())L.push(['users','users/'+uid,me()]);
  return L}
 const SERVER=new Set(['seen','tok','moved']); // written on their own, never from the screen's copy
 /* a page that writes far more than a person can is broken: stop it before it uses up the day's free quota */
 let bursts=[];const tooMany=()=>{const t=Date.now();bursts=bursts.filter(x=>t-x<6e4);bursts.push(t);if(bursts.length<=80)return false;ready=false;console.error('stopped: too many writes');S.msg='التطبيق أوقف الحفظ لحماية بياناتك. أغلقه وافتحه من جديد.';paint();return true};
 function flush(){
  clearTimeout(timer);timer=0;const wrote=new Set();if(!ready||!me())return wrote;
  const w=db.batch(),mine={},notes=[];let n=0;
  if(boss())S.units.forEach(u=>u.spaces.forEach(x=>x.ref&&store({r:x.ref},u.id,{set:(r,d)=>{track(r.set(d)).catch(fail)}},1)));
  S.units.forEach(u=>store({ph:u.ph,ins:u.ins,chat:u.chat},u.id,{set:(r,d)=>{track(r.set(d)).catch(fail)}}));
  S.issues.forEach(i=>{if(!i._id)store(i,i.u,{set:(r,d)=>{track(r.set(d)).catch(fail)}})});
  const live=new Set();
  for(const[kind,path,o]of current()){const d=clean(kind,o);live.add(path);const old=base[path];
   if(!old&&kind==='users')continue; // accounts are made elsewhere, never from here
   if(!old){w.set(db.doc(path),d);mine[path]=d;n++;wrote.add(kind)}
   else{const ch={};for(const k in d)if(!(kind==='users'&&SERVER.has(k))&&js(d[k])!==js(old[k]))ch[k]=d[k];if(Object.keys(ch).length){w.update(db.doc(path),ch);mine[path]=ch;n++;wrote.add(kind)}}
   base[path]=d}
  if(boss())for(const path in base)if(/^(units|issues|low)\//.test(path)&&!live.has(path)){w.delete(db.doc(path));delete base[path];n++;wrote.add(path.split('/')[0])}
  for(const side of['boss','work'])for(const x of S.inbox[side])if(!x._id){x._id=rid();const to=side==='boss'?'boss':x.to;if(!to)continue;w.set(db.doc(`inbox/${to}/items/${x._id}`),{k:x.k,u:x.u??null,n:x.n||(x.u?un(x.u):''),t:x.t});n++;notes.push([to,x._id]);rset(L=>[...L,[to,x._id,uid,Date.now()]])}
  if(n&&tooMany())return wrote;
  if(n){sent.push(mine);track(w.commit()).then(()=>notes.forEach(x=>ring(...x))).catch(fail).finally(()=>{sent=sent.filter(x=>x!==mine)})}
  return wrote}
 const ring=(to,id)=>call({to,id}).then(r=>{if(r&&r.status<500)rset(L=>L.filter(x=>x[1]!==id))});
 const call=async o=>{if(!PUSH_URL||!auth.currentUser)return;try{return await fetch(PUSH_URL,{method:'POST',keepalive:true,headers:{authorization:'Bearer '+await auth.currentUser.getIdToken(),'content-type':'application/json'},body:JSON.stringify(o)})}catch(e){console.warn(e)}}; // the notice itself is already saved
 const fail=e=>{console.error(e);S.msg='ما انحفظ آخر تعديل. تأكد من الاتصال وحاول مرة ثانية.';paint()};
 c.save=()=>{if(ready&&!timer)timer=setTimeout(flush,350)};
 addEventListener('pagehide',()=>{if(timer)flush()});

 /* ---- incoming ---- */
 let raf=0;const paint=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;c.follow();draw(true);camera.refresh();translateNew()})};
 function take(kind,docs,make){if(flush().has(kind))return; // our own newer change is on its way back
  for(const p in base)if(p.startsWith(kind+'/'))delete base[p];
  S[kind]=docs.map(d=>{const o=d.data();for(const m of sent)Object.assign(o,JSON.parse(js(m[`${kind}/${d.id}`]||{})));base[`${kind}/${d.id}`]=JSON.parse(js(o));return make(o,d.id)});paint()}
 const on=(q,f)=>subs.push(q.onSnapshot(f,e=>{console.error(e);if(e.code==='permission-denied')paint()}));
 function inbox(to,side){let first=true,mine=[];on(db.collection(`inbox/${to}/items`).orderBy('t','desc').limit(60),q=>{
  const old=new Set(mine);mine=q.docs.map(d=>d.id);
  S.inbox[side]=[...S.inbox[side].filter(x=>!x._id||x._src!==to&&!mine.includes(x._id)),...q.docs.map(d=>{const x=d.data();return{...x,_id:d.id,_src:to,to:null,new:x.t>(me()?.bell||0)?1:0}})].sort((a,b)=>b.t-a.t);
  if(!first)q.docs.filter(d=>!old.has(d.id)&&d.data().t>since).forEach(d=>{c.chime(URGENT.has(d.data().k)?'ring':'soft');alertNow(d.data())});first=false;paint()})}
 /* the app's own sound: phones only let a page play it while it is open, and only after a first tap */
 const URGENT=new Set(['noack','moved','nOut','nNew','nRedo','nSoon','late','co','report','done','issue']),tone={};let ac=null,rang=0;
 const wake=()=>{const A=window.AudioContext||window.webkitAudioContext;if(!A)return;ac??=new A();if(ac.state!=='running')ac.resume().catch(()=>{});for(const n of['ring','soft'])tone[n]??=fetch(n+'.mp3').then(r=>r.arrayBuffer()).then(b=>new Promise((y,x)=>ac.decodeAudioData(b,y,x))).catch(()=>{delete tone[n]})};
 addEventListener('pointerdown',wake,true);addEventListener('keydown',wake,true);
 c.chime=async(n,force)=>{if(!ac||!force&&Date.now()-rang<3000&&!(n==='ring'&&c.last==='soft'))return;rang=Date.now();const b=await tone[n];if(!b||ac.state!=='running')return;const x=ac.createBufferSource();x.buffer=b;x.connect(ac.destination);x.start();c.played=(c.played||0)+1;c.last=n};
 c.sound=l=>{const t=T[l],ios=/iPhone|iPad/.test(navigator.userAgent);return `<section class="panel" id="snd"><h2>${t.sndT}</h2><p class="m">${t.sndP}</p><button class="btn alt" data-a="chime">${t.sndGo}</button>${ios?`<p class="m">${t.sndI}</p>`:`<p class="m">${t.sndA}</p><a class="link" href="ring.mp3" download="tajheez-ringtone.mp3">${t.sndD}</a>`}</section>`};
 const named=x=>({title:boss()?BN[x.k]:T[S.lang][x.k],body:x.n||''});
 function alertNow(x){if(VAPID_KEY||typeof Notification==='undefined'||Notification.permission!=='granted')return;const m=named(x);navigator.serviceWorker?.ready.then(r=>r.showNotification(m.title,{body:m.body,icon:'icon-192.png',dir:'auto'}))}
 /* a tapped phone notice: sw.js leaves what was tapped, and the page opens its place once the data is here */
 let want=null;const tray=()=>navigator.serviceWorker?.getRegistration?.().then(r=>r?.getNotifications?.()).then(L=>L?.forEach(n=>n.close())).catch(()=>{});
 const tapped=async()=>{try{const k=await caches.open('tap'),r=await k.match('tap');if(!r)return;await k.delete('tap');const x=await r.json();if(x.id==='try'){if(gOn()&&gAt()==='bell'){gMove(1);paint()}return}if(Date.now()-x.at<12e4){want={...x,till:Date.now()+2e4};paint()}}catch(e){}};
 c.follow=()=>{if(!want||!ready||S.ed)return;const L=inboxAll(),same=L.filter(x=>x.n===want.body||x.n&&want.body.startsWith(x.n)),x=want.id&&L.find(x=>x._id===want.id)||same.find(x=>named(x).title===want.title)||L.find(x=>named(x).title===want.title)||same[0];
  if(x&&goTo(x)){want=null;return paint()}
  if(Date.now()>want.till){want=null;if(!S.bell){act.bell();paint()}}else setTimeout(paint,700)};
 const inboxAll=()=>S.role==='boss'?S.inbox.boss:S.inbox.work;
 addEventListener('visibilitychange',()=>{if(!document.hidden){tapped();setTimeout(tapped,900)}});navigator.serviceWorker?.addEventListener('message',tapped);
 let opened='',seenAt=0;
 function open(m){const key=m.r+m.st;if(opened===key)return;opened=key;subs.splice(1).forEach(f=>f());base={};ready=m.st==='on';if(ready){settle();navigator.storage?.persist?.().catch(()=>{})}
  S.units=[];S.issues=[];S.log=[];S.low=[];S.outs=[];S.plan=[];S.mine=null;S.inbox={boss:[],work:[]};S.role=m.r==='work'?'work':'boss';if(!ready)return;
  const unit=(o,id)=>({...o,who:o.who||null}),keep=(o,id)=>({...o,_id:id});
  if(boss()){on(db.collection('units'),q=>take('units',q.docs,unit));on(db.collection('issues'),q=>take('issues',q.docs.sort((a,b)=>b.data().t-a.data().t),keep));on(db.collection('low'),q=>take('low',q.docs,o=>o));
   on(db.collection('invites'),q=>{S.inv=q.docs.map(d=>({...d.data(),id:d.id}));paint()});on(db.collection('outs').where('t','>',Date.now()-5*864e5),q=>take('outs',q.docs,(o,id)=>({...o,id})));subs.push(db.doc('qisma/now').onSnapshot(d=>{if(d.exists){const x=d.data();S.bk={at:x.at,ok:x.ok||0,units:x.units||[],list:x.list||[]};paint()}},e=>console.error(e)));call({sync:1});
   on(db.collection('log').orderBy('ok','desc').limit(80),q=>take('log',q.docs,keep));on(db.collection('users'),q=>{const gone=q.docs.filter(d=>d.data().moved==='x');if(gone.length&&me()?.r==='owner'&&!swept){swept=1;gone.forEach(d=>d.ref.delete().catch(()=>{}))} /* deleted before the rules allowed it */
    take('users',q.docs.filter(d=>!d.data().moved),(o,id)=>({...o,id}));S.users.forEach(x=>{if(x.st==='on'&&x.inv&&!x.seen&&x.inv<Date.now())x.st='off'});S.to??=crew()[0]?.id??null});inbox('boss','boss')}
  else{on(db.collection('units').where('see','array-contains',uid),q=>take('units',q.docs,unit));inbox(uid,'work');
   on(db.doc('plan/'+uid),d=>{S.plan=d.exists?d.data().list||[]:[];paint()});on(db.doc(`stats/${uid}/m/${ymd().slice(0,7)}`),d=>{S.mine=d.exists?d.data():null;paint()})}}
 let greeted=0,swept=0;
 function signed(user){
  subs.forEach(f=>f());subs=[];base={};ready=false;opened='';uid=user?.uid||null;
  if(!user){S={...JSON.parse(js(EMPTY)),f:S.f,msg:S.msg};c.boot=false;fromLink();return paint()}
  c.boot=true;paint();S.me=uid;const ref=db.doc('users/'+uid),google=user.providerData?.some(p=>p.providerId==='google.com');
  subs.push(ref.onSnapshot(async d=>{
   if(!d.exists){if(d.metadata?.fromCache)return;let p=pending;pending=null;
    if(!p&&google)try{const em=user.email.toLowerCase(),who=(user.displayName||em).slice(0,60),b={name:who,tel:em,st:'on',lang:'ar',seen:0,bell:0};
     if(em===OWNER_EMAIL)p={...b,r:'owner'};else{const v=await db.doc('invites/'+em).get();p=v.exists?{...b,r:v.data().r,name:v.data().name,lang:v.data().lang||'ar'}:{...b,r:'work',st:'new',lang:S.f.lang}}}catch(e){err=code(e);return auth.signOut()}
    if(!p){err='eWrong';return auth.signOut()}
    const jid=rid();return ref.set(p).then(()=>p.st==='on'&&p.r!=='owner'&&db.doc('invites/'+p.tel).delete().catch(()=>{})).then(()=>p.st==='new'&&db.doc('inbox/boss/items/'+jid).set({k:'join',u:null,n:p.name,t:Date.now()}).then(()=>ring('boss',jid))).catch(()=>{err='eBad';auth.signOut()})}
   const m={...d.data(),id:uid};if(m.inv&&!m.seen&&(m.inv<Date.now()||m.st==='off')){err='iBad';return auth.signOut()}const first=m.inv&&!m.seen&&m.st==='on'&&!greeted;if(m.st==='off'&&linkCode())return auth.signOut();c.boot=false;S.lang=m.lang;
   S.users=S.users.some(x=>x.id===uid)?S.users.map(x=>x.id===uid?m:x):[...S.users,m]; // screen copy and server copy always move together
   open(m);base['users/'+uid]=clean('users',m);if(ready&&Date.now()-(m.seen||0)>6e5&&Date.now()-seenAt>6e5){seenAt=Date.now();ref.update({seen:seenAt}).catch(()=>{})}if(ready)burn().catch(()=>{});if(first){greeted=1;tell('boss','in',null,m.name);S.page='in'}paint()},e=>{console.error(e);err=code(e);auth.signOut()}))}

 /* ---- accounts ---- */
 /* personal invitation: a one-time account name and password made from 8 digits. The first entry changes the password to a random one that nobody knows, so the link works once;
    firestore.rules refuses an invitation that was not used before its time ended. The fragment (#i=) never leaves the phone */
 const invMail=k=>`i${k}.inv@${FIREBASE_CONFIG.projectId}.firebaseapp.com`,invPass=k=>k+'#inv',BURN='tajheez-burn';
 const burn=()=>{let b=0;try{b=localStorage.getItem(BURN)}catch(e){}if(!b||!auth.currentUser)return Promise.resolve();return auth.currentUser.updatePassword([...crypto.getRandomValues(new Uint8Array(24))].map(x=>x.toString(36)).join('')).then(()=>localStorage.removeItem(BURN))};
 c.useInv=async k=>{try{await auth.signInWithEmailAndPassword(invMail(k),invPass(k));try{localStorage.setItem(BURN,1)}catch(e){}try{await burn()}catch(e){console.error(e.code||e);if(/credential|expired|not-found/.test(e.code)){await auth.signOut();return'iBad'}}return auth.currentUser?'':'iBad' /* an old invitation is signed out again at once */}catch(e){const r=code(e);return r==='eWrong'?'iBad':r}};
 c.makeInv=async x=>{const k=inv8(),till=Date.now()+DAY1,{id:_,nid:_2,...d}=x,id=await addUser(null,0,invPass(k),{...clean('users',d),st:'on',seen:0,inv:till},invMail(k));x.nid=id;if(x.id)await moveTo(x,id);return k};
 /* the same person on a new account: the old phone is signed out and the tasks follow */
 const moveTo=async(x,id,w=db.batch())=>{w.update(db.doc('users/'+x.id),{st:'off',moved:id});S.units.filter(u=>u.who===x.id||u.alt===x.id||u.team?.includes(x.id)).forEach(u=>{const team=(u.team||[]).map(i=>i===x.id?id:i),who=u.who===x.id?id:u.who||'';w.update(db.doc('units/'+u.id),{who,team,alt:u.alt===x.id?id:u.alt||null,see:who?[who]:team})});await w.commit();const ym=ymd().slice(0,7),rec=await db.doc(`stats/${x.id}/m/${ym}`).get();if(rec.exists)await db.doc(`stats/${id}/m/${ym}`).set(rec.data())};
 async function addUser(tel,v,pin,data,as){const name='s'+Date.now(),app=firebase.initializeApp(FIREBASE_CONFIG,name); // second app, so the supervisor stays signed in
  try{const r=await app.auth().createUserWithEmailAndPassword(as||mail(tel,v),pin);await db.doc('users/'+r.user.uid).set(data);await app.auth().signOut();return r.user.uid}finally{app.delete()}}
 c.submit=async(f,name,tel,p)=>{try{
  if(tel.includes('@')){const had=(await db.collection('users').where('tel','==',tel).get()).docs.find(d=>d.data().moved==='x');if(had){await had.ref.update({st:'on',moved:null});S.nf=0;S.f.name=S.f.tel='';S.msg='رجع '+had.data().name+' للفريق بنفس حسابه';return}await db.doc('invites/'+tel).set({r:newRole(),name:name.slice(0,60),lang:newRole()==='sup'?'ar':S.add?.lang||'ar',by:uid,t:Date.now()});S.nf=0;S.f.name=S.f.tel='';S.msg='أُضيف '+name+'. يدخل بزر Google بنفس البريد';return}
  const v=await version(tel);
  if(f==='login')await auth.signInWithEmailAndPassword(mail(tel,v),p);
  else if(f==='reg'){pending={r:'work',name:name.slice(0,60),tel,st:'new',lang:S.f.lang,seen:0,bell:0};await auth.createUserWithEmailAndPassword(mail(tel,v),p)}
  else{const n=newPin(),id=await addUser(tel,v,n,{r:newRole(),name:name.slice(0,60),tel,st:'on',lang:newRole()==='sup'?'ar':S.add?.lang||'ar',seen:0,bell:0});shown={id,v:n};S.nf=0;S.f.name=S.f.tel='';S.msg=(newRole()==='sup'?'أُضيف المشرف ':'أُضيف العامل ')+name}
  pin=''}catch(e){console.error(e.code||e);pending=null;err=code(e)}};
 const approve0=act.approve;
 Object.assign(act,{
  /* the worker's own month: counted here at approval, readable only by that worker */
  approve:()=>{const u=cur(),w=u?.who,b=u?.back||0,ym=ymd().slice(0,7);approve0();if(w){const I=firebase.firestore.FieldValue.increment;db.doc(`stats/${w}/m/${ym}`).set({n:I(1),first:I(b?0:1)},{merge:true}).catch(e=>console.error(e))}},
  chime:()=>{wake();c.chime('ring',1);return true},
  syncQ:()=>{call({sync:1}).then(()=>{S.msg='انفحصت حجوزات قسمة الآن';paint()})},
  uninv:v=>{db.doc('invites/'+v).delete().then(()=>{S.msg='انلغت الدعوة';paint()}).catch(fail)},
  google:()=>{const p=new firebase.auth.GoogleAuthProvider();p.setCustomParameters({prompt:'select_account'});auth.signInWithPopup(p).catch(e=>{if(/popup-blocked|not-supported/.test(e.code))return auth.signInWithRedirect(p);if(!/popup-closed|cancelled/.test(e.code)){err=code(e);draw()}})},
  exit:()=>{kept=null;flush();if(pending0()){S.msg=T[boss()?'ar':S.lang].offX;return}said={};localStorage.removeItem('tajheez-tr');auth.signOut()},ask:v=>{sure=v;shown=null},
  /* deleted: signed out at once and gone from the lists; the number can be used again. The record itself goes as soon as firestore.rules allow it */
  delP:v=>{const x=user(v);if(!x||x.r==='owner'||me().r!=='owner')return;sure=0;S.msg='انحذف '+x.name+freeUp(x);S.users=S.users.filter(y=>y.id!==v);
   (async()=>{const w=db.batch(),ref=db.doc('users/'+v);w.update(ref,{st:'off',moved:'x'});if(x.tel&&!x.tel.includes('@'))w.set(db.doc('logins/'+x.tel),{v:await version(x.tel)+1});await w.commit();ref.delete().catch(()=>{})})().catch(fail)},
  unlock:v=>{user(v).st='on';S.msg='رجع حساب '+user(v).name},accept:v=>{user(v).st='on';S.msg='صار '+user(v).name+' من الفريق'},reject:v=>{user(v).st='off'},
  who:v=>{const u=cur();if(u.who===v)return;u.who=v;if(u.st==='dirty')arm(u);if(u.st!=='review')tell('work',newK(u),u.id)},
  lang:v=>{S.lang=v;me().lang=v},
  bell:()=>{const b=!S.bell;stash();clean2();S.bell=b?1:0;if(b){inboxSeen();tray()}},
  ok:v=>{const u=cur();u.sup[v]='ok';S.low=S.low.filter(x=>!(x.k===v&&x.u===u.id));if(!boss())db.doc(`low/${u.id}_${v}`).delete().catch(fail)},
  no:v=>{const u=cur();if(u.sup[v]==='out')return;u.sup[v]='out';db.doc(`low/${u.id}_${v}`).set({k:v,u:u.id}).catch(fail);tell('boss','low',u.id)},
  notif:()=>{Notification.requestPermission().then(p=>{if(p==='granted')token();draw()})},
  fresh:v=>{const x=user(v),n=newPin();sure=0;(async()=>{try{const old=await version(x.tel),{id:_,...d}=x,id=await addUser(x.tel,old+1,n,{...clean('users',d),seen:0});
    const w=db.batch();w.set(db.doc('logins/'+x.tel),{v:old+1});await moveTo(x,id,w);shown={id,v:n}}catch(e){fail(e)}draw()})()},
  delU:()=>{if(me().r!=='owner'){sure=0;S.msg='حذف الشقة للمشرف الرئيسي فقط';return}const id=S.open;hideQ(cur()?.q);S.units=S.units.filter(x=>x.id!==id);S.log=S.log.filter(x=>x.u!==id);S.issues=S.issues.filter(x=>x.u!==id);S.low=S.low.filter(x=>x.u!==id);clean2();S.msg='انحذفت الشقة';flush();
    for(const k of['log','photos'])db.collection(k).where('u','==',id).get().then(q=>q.docs.forEach(d=>d.ref.delete())).catch(fail)}});
 /* the monthly report reads that month once, and again only after a new approval */
 const mlog={};c.month=(a,b)=>{const top=S.log[0]?.ok||0,k=mlog[a];if(!k||k.top!==top){const keep=k?.L||null;mlog[a]={top,L:keep};db.collection('log').where('ok','>',a-1).where('ok','<',b).get().then(q=>{mlog[a]={top,L:q.docs.map(d=>d.data())};paint()}).catch(e=>{console.error(e);mlog[a].L??=[];paint()})}return mlog[a].L};
 /* backup copies are made by worker/ into Cloudflare; only the main supervisor can reach them. Restoring adds what was deleted and never touches what exists */
 let bks=null,bkWork='',bkPlan=null;const bk=async o=>{const r=await call({bk:o});if(!r||!r.ok)throw Error('backup '+(r?.status||'net'));return r.json()};
 const dec=v=>'mapValue'in v?Object.fromEntries(Object.entries(v.mapValue.fields||{}).map(([k,x])=>[k,dec(x)])):'arrayValue'in v?(v.arrayValue.values||[]).map(dec):'nullValue'in v?null:'integerValue'in v?+v.integerValue:Object.values(v)[0];
 const docs=(j,k)=>(j[k]||[]).filter(x=>x.document).map(x=>[x.document.name.split('/').pop(),dec({mapValue:{fields:x.document.fields||{}}})]);
 const when2=t=>day(t)+' '+clock(t);
 c.bkPanel=()=>{if(me()?.r!=='owner'||!PUSH_URL)return'';if(!bks&&!bkWork){bkWork='list';bk({op:'list'}).then(j=>{bks=j.L}).catch(()=>{bks='x'}).finally(()=>{bkWork='';paint()})}
  const L=Array.isArray(bks)?bks:[];return `<section class="panel" id="bk"><h2>النسخة الاحتياطية</h2><p class="m">نسخة كل أسبوعين لحالها، محفوظة خارج Firebase. فيها الشقق والمكونات والحسابات والسجل والبلاغات، بدون الصور لأن حجمها كبير.</p>${bks==='x'?'<p class="alert">ما قدرت أوصل للنسخ الآن.</p>':!bks?'<p class="m" role="status">جاري التحميل…</p>':L.length?L.map(t=>`<div class="per"><strong>${when2(t)}</strong>${bkPlan?.t===t?`<p class="fine">${bkPlan.say}</p>${bkPlan.n?`<div class="chips"><button class="k" aria-pressed="true" data-a="bkYes">نعم، رجّعها</button><button data-a="bkNo">تراجع</button></div>`:''}`:`<div class="chips"><button data-a="bkGet" data-v="${t}">تنزيل</button><button data-a="bkBack" data-v="${t}">رجّع المحذوف</button></div>`}</div>`).join(''):'<p class="m">ما فيه نسخ للحين.</p>'}<button class="btn alt" data-a="bkNow">${bkWork==='now'?'جاري أخذ النسخة…':'خذ نسخة الآن'}</button></section>`};
 const bkRun=(name,p,bad)=>{bkWork=name;p.catch(e=>{console.error(e);S.msg=bad}).finally(()=>{bkWork='';paint()})};
 Object.assign(act,{
  bkNow:()=>{if(bkWork)return;bkRun('now',bk({op:'now'}).then(j=>{bks=j.L;S.msg='انحفظت نسخة جديدة'}),'ما انحفظت النسخة. حاول مرة ثانية.')},
  bkGet:v=>{bkRun('get',bk({op:'get',t:+v}).then(j=>{const o=Object.fromEntries(Object.keys(j).filter(k=>Array.isArray(j[k])).map(k=>[k,Object.fromEntries(docs(j,k))])),a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify({at:new Date(+v).toISOString(),...o},null,1)],{type:'application/json'}));a.download='tajheez backup '+new Date(+v+108e5).toISOString().slice(0,10)+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),6e4)}),'ما نزلت النسخة. حاول مرة ثانية.')},
  bkBack:v=>{bkRun('plan',bk({op:'get',t:+v}).then(async j=>{const have=new Set(S.units.map(u=>String(u.id))),U0=docs(j,'units').filter(([i])=>!have.has(i)),logs=new Set((await db.collection('log').get()).docs.map(d=>d.id)),G=docs(j,'log').filter(([i])=>!logs.has(i));
   bkPlan={t:+v,U0,G,n:U0.length+G.length,say:U0.length+G.length?`محذوف وموجود في النسخة: ${U0.length?'شقق ('+U0.map(x=>esc(x[1].name)).join('، ')+')':''}${U0.length&&G.length?' و':''}${G.length?G.length+' من سجل التنظيف':''}. الصور المحذوفة ما ترجع.`:'ما فيه شي محذوف. كل اللي في النسخة موجود عندك.'}}),'ما قدرت أفتح النسخة. حاول مرة ثانية.')},
  bkNo:()=>{bkPlan=null},
  bkYes:()=>{const p=bkPlan;bkPlan=null;if(!p)return;const W=[...p.U0.map(([i,d])=>['units/'+i,{...d,st:'ready',who:'',redo:null,see:d.team||[]}]),...p.G.map(([i,d])=>['log/'+i,d])];
   bkRun('back',(async()=>{for(let i=0;i<W.length;i+=300){const w=db.batch();W.slice(i,i+300).forEach(([q,d])=>w.set(db.doc(q),d));await w.commit()}S.msg='رجع المحذوف: '+W.length})(),'ما رجعت كل البيانات. حاول مرة ثانية.')}});
 addEventListener('hashchange',()=>{if(linkCode()&&me()?.st==='off')auth.signOut()});
 const clean2=()=>{const l=S.lang;act.close();S.lang=l};
 const inboxSeen=()=>{const t=Date.now(),m=me();for(const k in S.inbox)S.inbox[k].forEach(x=>x.new=0);m.bell=t};
 c.banner=l=>{const t=T[l],ios=/iPhone|iPad/.test(navigator.userAgent),box=(x,b='')=>`<section class="panel" id="push"><p>${x}</p>${b}</section>`;
  if(typeof Notification==='undefined')return ios&&!navigator.standalone?box(t.pushIos):'';
  return Notification.permission==='default'?box(t.pushOn,`<button class="btn" data-a="notif">${t.askN}</button>`):Notification.permission==='denied'?box(t.pushNo):''};
 c.canAsk=()=>typeof Notification!=='undefined'&&'serviceWorker'in navigator&&Notification.permission==='default';
 async function token(){if(!VAPID_KEY||!firebase.messaging?.isSupported?.())return;try{const t=await firebase.messaging().getToken({vapidKey:VAPID_KEY,serviceWorkerRegistration:await navigator.serviceWorker.ready});if(t)await db.doc('users/'+uid).update({tok:firebase.firestore.FieldValue.arrayUnion(t)})}catch(e){console.error(e)}}
 /* what others wrote is translated as it arrives, by worker/, and kept on this phone; the saved message always stays as it was written */
 let said={},busy={},failed={},tq=0;try{said=JSON.parse(localStorage.getItem('tajheez-tr'))||{}}catch(e){}
 const tk=(n,l)=>l+'|'+n.txt;c.said=(n,l)=>({t:n.tr[l]||said[tk(n,l)],fail:!!failed[tk(n,l)]});
 batch=async(ns,l,force)=>{listen(ns.filter(n=>n?.v).reverse(),l,force);if(!PUSH_URL||!auth.currentUser||!ready||l!==(boss()?'ar':S.lang))return; // each phone translates only what its owner reads
  const L=[...new Set(ns.filter(n=>n&&n.txt&&n.from!==l&&!n.tr[l]).map(n=>n.txt))].filter(x=>{const k=l+'|'+x;return!said[k]&&!busy[k]&&(force||!failed[k]||failed[k].n<4&&Date.now()-failed[k].t>3e4)&&x.length<=1500}).slice(-20);
  if(!L.length)return;const ks=L.map(x=>l+'|'+x);ks.forEach(k=>{busy[k]=1;if(force)delete failed[k]});
  try{const r=await fetch(PUSH_URL,{method:'POST',headers:{authorization:'Bearer '+await auth.currentUser.getIdToken(),'content-type':'application/json'},body:JSON.stringify({tr:{to:l,texts:L}})}),{t}=await r.json();if(!t||t.length!==L.length)throw 0;
   ks.forEach((k,i)=>{said[k]=t[i];delete failed[k]});const all=Object.keys(said);all.slice(0,-400).forEach(k=>delete said[k]);try{localStorage.setItem('tajheez-tr',JSON.stringify(said))}catch(e){}}
  catch(e){ks.forEach(k=>failed[k]={n:(failed[k]?.n||0)+1,t:Date.now()});setTimeout(paint,31e3)}
  ks.forEach(k=>delete busy[k]);paint()};
 /* voice messages: worker/ writes down what was said and translates it; the sound itself always stays */
 const hk=(n,l)=>'v|'+l+'|'+n.v;c.heard=(n,l)=>{try{return JSON.parse(said[hk(n,l)]||'{}')}catch(e){return{}}};
 c.vox=(n,l)=>{const k=hk(n,l),x=c.heard(n,l);if(!PUSH_URL)return'';if(n.from==='am')return `<span class="o">${NOAM[l]}</span>`;if(!said[k])return `<span class="o">${failed[k]?`${T[l].trF} <button data-a="retry">${T[l].retry}</button>`:T[l].trW}</span>`;return x.o?`<span class="o">${AUTO[l]}</span><span dir="auto">${esc(x.o)}</span>${x.t&&x.t!==x.o?`<span class="tl" dir="auto">${esc(x.t)}</span>`:''}`:`<span class="o">${NOH[l]}</span>`};
 const AUTO={ar:'كتابة تلقائية، ممكن فيها أخطاء:',en:'Written automatically, may have mistakes:',ur:'خودکار تحریر، غلطی ہو سکتی ہے:',bn:'স্বয়ংক্রিয় লেখা, ভুল থাকতে পারে:',am:'በራስ-ሰር የተጻፈ፣ ስህተት ሊኖረው ይችላል፦'};
 /* tested: the free speech-to-text writes nonsense for Amharic, so it is not used there */
 const NOAM={ar:'الكتابة التلقائية ما تفهم الأمهرية. اسمعها، أو اطلب منه يكتبها.',en:'Automatic writing does not understand Amharic. Listen, or ask for it in writing.',ur:'خودکار تحریر امہاری نہیں سمجھتی۔ سنیں، یا لکھ کر بھیجنے کو کہیں۔',bn:'স্বয়ংক্রিয় লেখা আমহারিক বোঝে না। শুনুন, বা লিখে পাঠাতে বলুন।',am:'በራስ-ሰር መጻፍ አማርኛ አይረዳም። ያዳምጡ።'};
 const NOH={ar:'ما قدرنا نكتب الكلام، اسمع الرسالة.',en:'Could not write it down. Please listen.',ur:'لکھا نہیں جا سکا، پیغام سنیں۔',bn:'লেখা যায়নি, বার্তাটি শুনুন।',am:'መጻፍ አልተቻለም፣ እባክዎ ያዳምጡ።'};
 let hearing=0;const listen=async(ns,l,force)=>{if(hearing||!PUSH_URL||!auth.currentUser||!ready)return;const n=ns.find(n=>n&&n.from!=='am'&&n.v?.startsWith('ph:')&&!n.txt&&!said[hk(n,l)]&&(force||!failed[hk(n,l)]||failed[hk(n,l)].n<4&&Date.now()-failed[hk(n,l)].t>3e4));if(!n)return;hearing=1;const k=hk(n,l);
  try{const r=await call({hear:{id:n.v.slice(3),from:n.from,to:l}});if(!r?.ok)throw Error('hear '+r?.status);const x=await r.json();said[k]=JSON.stringify({o:x.o||'',t:x.t||''});delete failed[k];try{localStorage.setItem('tajheez-tr',JSON.stringify(said))}catch(e){}}catch(e){failed[k]={n:(failed[k]?.n||0)+1,t:Date.now()};setTimeout(paint,31e3)}
  hearing=0;paint()};
 const translateNew=()=>{if(ready&&me()?.st==='on'&&!document.hidden){clearTimeout(tq);tq=setTimeout(()=>sync(),50)}};

 let tokP=null;dev={perm:()=>typeof Notification==='undefined'||!('serviceWorker'in navigator)?'none':Notification.permission,ask:()=>Notification.requestPermission().then(p=>{if(p==='granted')tokP=token()}),
  /* the real way round: worker/ sends it through Google to this phone. Without that, the phone shows one by itself */
  test:async()=>{const t=T[gl()];c.chime('ring',1);await tokP;const s=VAPID_KEY&&(await call({try:1}))?.status;if(s===200||s===429)return;const r=await navigator.serviceWorker.ready;await r.showNotification(t.gTn,{body:'🧹',icon:'icon-192.png',badge:'icon-192.png',dir:'auto',tag:'try',data:{id:'try'},vibrate:[180,90,180,90,420]})}};
 c.start=()=>{navigator.serviceWorker?.register('sw.js').catch(()=>{});
  if(FIREBASE_CONFIG.apiKey==='PASTE_HERE'){c.boot=false;app.innerHTML='<section class="panel"><h2>باقي ربط Firebase</h2><p>أضف بيانات المشروع في الملف config.js.</p></section>';return}
  firebase.initializeApp(FIREBASE_CONFIG);auth=firebase.auth();db=firebase.firestore();db.enablePersistence({synchronizeTabs:true}).catch(()=>{});
  draw();tapped();auth.onAuthStateChanged(u=>{signed(u);if(u&&typeof Notification!=='undefined'&&Notification.permission==='granted')setTimeout(token,4000)})};
 return c})();
cloud.start();
