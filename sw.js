/* Keeps a copy of the game on the phone, so it can be played without a connection after the first visit.
   When there is a connection the newest version is always used, and the copy is updated. */
const NAME='super-awesome-cricket-1';
const FILES=["./", "manifest.webmanifest", "icon-192.png", "icon-192.png?v=2", "icon-512.png", "crowd/cheer-1.mp3", "crowd/cheer-2.mp3", "crowd/cheer-3.mp3", "crowd/cheer-4.mp3", "crowd/cheer-5.mp3", "crowd/claps-1.mp3", "crowd/claps-2.mp3", "crowd/four-1.mp3", "crowd/four-2.mp3", "crowd/four-3.mp3", "crowd/four-4.mp3", "crowd/lift-1.mp3", "crowd/lift-2.mp3", "crowd/lift-3.mp3", "crowd/lift-4.mp3", "crowd/murmur-1.mp3", "crowd/murmur-2.mp3", "crowd/roar-1.mp3", "crowd/roar-2.mp3"];
/* the lettering: the style sheet, then the font files it lists */
const FONT='https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;800&family=Barlow:wght@500;700&display=swap';
const letters=c=>fetch(FONT).then(r=>{const k=r.clone();return c.put(FONT,k).then(()=>r.text())}).then(t=>Promise.all([...t.matchAll(/\/\* latin \*\/[^}]*url\(([^)]+)\)/g)].map(m=>c.add(m[1]))));
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(NAME).then(c=>Promise.all(FILES.map(f=>c.add(new Request(f,{cache:'reload'})).catch(()=>{}))).then(()=>letters(c)).catch(()=>{})))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('super-awesome-cricket-')&&n!=NAME).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(q.method!='GET')return;
 const page=q.mode=='navigate',font=/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);if(u.origin!=location.origin&&!font)return;
 const key=page?'./':q,saved=()=>caches.open(NAME).then(c=>c.match(key,{ignoreVary:true}));
 /* files that never change come from the copy. The page itself comes from the network, unless that takes too long */
 if(!page)return e.respondWith(saved().then(r=>r||fetch(q).then(r=>{if(r.ok||r.type=='opaque'){const k=r.clone();e.waitUntil(caches.open(NAME).then(c=>c.put(key,k)))}return r})));
 const net=fetch(q).then(r=>{if(r.ok){const k=r.clone();return caches.open(NAME).then(c=>c.put(key,k)).then(()=>r)}return r});
 e.waitUntil(net.catch(()=>{}));
 e.respondWith(Promise.race([net,new Promise(ok=>setTimeout(ok,4000))]).catch(()=>null).then(r=>r||saved().then(c=>c||net)))});
