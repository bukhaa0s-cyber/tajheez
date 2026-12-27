self.addEventListener('install',()=>self.skipWaiting());self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('push',e=>{let m={};try{m=e.data.json().data||{}}catch(_){}e.waitUntil(self.registration.showNotification(m.title||'تجهيز الشقق',{body:m.body||'',icon:'icon-192.png',badge:'icon-192.png',dir:'auto',data:{id:m.id||''},vibrate:[180,90,180,90,420]}))});
self.addEventListener('notificationclick',e=>{const n=e.notification;n.close();e.waitUntil((async()=>{
 await (await caches.open('tap')).put('tap',new Response(JSON.stringify({title:n.title,body:n.body||'',id:n.data?.id||'',at:Date.now()})));
 const l=(await clients.matchAll({type:'window',includeUncontrolled:true})).filter(c=>c.url.startsWith(self.registration.scope));
 if(l[0]){await l[0].focus().catch(()=>{});l[0].postMessage('tap')}else await clients.openWindow('./')})())});
