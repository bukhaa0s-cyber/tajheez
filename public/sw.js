self.addEventListener('install',()=>self.skipWaiting());self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('push',e=>{let m={};try{m=e.data.json().data||{}}catch(_){}e.waitUntil(self.registration.showNotification(m.title||'تجهيز الشقق',{body:m.body||'',icon:'icon-192.png',badge:'icon-192.png',dir:'auto',data:{id:m.id||''},vibrate:[180,90,180,90,420]}))});
self.addEventListener('notificationclick',e=>{const n=e.notification;n.close();e.waitUntil((async()=>{
 await (await caches.open('tap')).put('tap',new Response(JSON.stringify({title:n.title,body:n.body||'',id:n.data?.id||'',at:Date.now()})));
 const l=(await clients.matchAll({type:'window',includeUncontrolled:true})).filter(c=>c.url.startsWith(self.registration.scope));
 if(l[0]){await l[0].focus().catch(()=>{});l[0].postMessage('tap')}else await clients.openWindow('./')})())});
/* the app itself opens without internet: the newest copy is used when it arrives within 4 seconds, otherwise the saved one */
const SHELL='shell-1',FB='https://www.gstatic.com/firebasejs/10.14.1/firebase-',keep=async(q,r)=>{if(r.status===200||r.type==='opaque')await (await caches.open(SHELL)).put(q,r.clone());return r};
self.addEventListener('install',e=>e.waitUntil(Promise.allSettled([fetch('./',{cache:'no-cache'}).then(async r=>{const v=/cloud\.js\?v=\w+/.exec(await r.clone().text());await keep('./',r);if(v)await keep(v[0],await fetch(v[0]))}),...['config.js','manifest.webmanifest','icon-192.png','ring.mp3','soft.mp3'].map(u=>fetch(u,{cache:'no-cache'}).then(r=>keep(u,r))),...['app','auth','firestore','messaging'].map(n=>fetch(FB+n+'-compat.js',{mode:'no-cors'}).then(r=>keep(FB+n+'-compat.js',r)))])));
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!=='GET')return;
 if(u.href.startsWith(FB)||u.hostname==='fonts.googleapis.com'||u.hostname==='fonts.gstatic.com')return e.respondWith(caches.match(q.url).then(c=>c||fetch(q).then(r=>keep(q.url,r))));
 if(!u.href.startsWith(self.registration.scope))return;const key=q.mode==='navigate'?self.registration.scope:u.href,old=()=>caches.open(SHELL).then(k=>k.match(key));
 e.respondWith((async()=>{const net=fetch(q).then(r=>keep(key,r)),slow=new Promise(y=>setTimeout(y,4000));e.waitUntil(net.catch(()=>{}));
  const r=await Promise.race([net.catch(()=>null),slow]);if(r)return r;return await old()||net})())});
