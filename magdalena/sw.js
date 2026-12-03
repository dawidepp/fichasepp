const V="fichas-magdalena-20261203012052";
const FILES=["./", "index.html", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png", "icon-maskable-512.png", "c1/e01.mp3", "c1/e02.mp3", "c1/e03.mp3", "c1/e04.mp3", "c1/e05.mp3", "c1/e06.mp3", "c1/e07.mp3", "c1/e08.mp3", "c1/e09.mp3", "c1/e10.mp3", "c1/e11.mp3", "c1/e12.mp3", "c1/e13.mp3", "c1/e14.mp3", "c1/e15.mp3", "c1/e16.mp3", "c1/e17.mp3", "c1/e18.mp3", "c1/e19.mp3", "c1/e20.mp3", "c1/e21.mp3", "c1/p01.mp3", "c1/p02.mp3", "c1/p03.mp3", "c1/p04.mp3", "c1/p05.mp3", "c1/p06.mp3", "c1/p07.mp3", "c1/p08.mp3", "c1/p09.mp3", "c1/p10.mp3", "c1/p11.mp3", "c1/p12.mp3", "c1/p13.mp3", "c1/p14.mp3", "c1/p15.mp3", "c1/p16.mp3", "c1/p17.mp3", "c1/p18.mp3", "c1/p19.mp3", "c1/p20.mp3", "c1/p21.mp3"];
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(V).then(c=>c.addAll(FILES)))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{
  const r=e.request;if(r.method!=="GET")return;
  if(r.mode==="navigate"){e.respondWith(fetch(r).then(res=>{const cp=res.clone();caches.open(V).then(c=>c.put("index.html",cp));return res}).catch(()=>caches.match("index.html")));return}
  e.respondWith(caches.match(r).then(hit=>hit||fetch(r).then(res=>{if(res.ok&&(r.url.startsWith(self.location.origin)||r.url.includes("fonts.g"))){const cp=res.clone();caches.open(V).then(c=>c.put(r,cp))}return res})))
});
