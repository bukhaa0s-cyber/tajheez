self.addEventListener('install',()=>self.skipWaiting());self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('push',e=>{let m={};try{m=e.data.json().data||{}}catch(_){}e.waitUntil(self.registration.showNotification(m.title||'تجهيز الشقق',{body:m.body||'',icon:'icon-192.png',badge:'icon-192.png',dir:'auto',vibrate:[180,90,180,90,420]}))});
self.addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(l=>l[0]?l[0].focus():clients.openWindow('./')))});
