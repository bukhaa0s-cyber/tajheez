/* In-page stand-in for the Firebase SDK, used only by tests. Strict where Firestore is strict; it does NOT check firestore.rules. */
(()=>{const R=[];let D={},ready=0,wait=[];const cp=o=>JSON.parse(JSON.stringify(o));
const check=(v,p,arr)=>{if(v===undefined)throw Error('undefined at '+p);if(Array.isArray(v)){if(arr)throw Error('nested array at '+p);v.forEach((x,i)=>check(x,p+'['+i+']',1))}else if(v&&typeof v==='object')for(const k in v){if(!k||/^__/.test(k))throw Error('bad key '+p);check(v[k],p+'.'+k)}};
const snap=(id,path)=>({id,exists:!!D[path],data:()=>D[path]&&cp(D[path]),metadata:{fromCache:!ready},ref:doc(path)});
const fire=()=>R.forEach(r=>{const v=ready+JSON.stringify(r.val());if(v!==r.last){r.last=v;setTimeout(()=>R.includes(r)&&r.f(r.get()),0)}});
window.__push=d=>{D=d;ready=1;wait.forEach(w=>w.forEach(one));fire()};
const one=o=>{if(o.t==='set')D[o.p]=o.d;else if(o.t==='del')delete D[o.p];else{const c=D[o.p];if(!c)return;for(const k in o.d)c[k]=o.d[k]&&o.d[k].__u?[...new Set([...(c[k]||[]),...o.d[k].__u])]:o.d[k]}};
const send=async ops=>{ops.forEach(o=>o.d&&check(o.d,o.p));ops=cp(ops);if(JSON.stringify(ops).length>9e6)throw Error('batch too big');window.__ops=(window.__ops||0)+ops.length;ops.forEach(one);wait.push(ops);fire();await window.__send(ops);wait.splice(wait.indexOf(ops),1)};
const listen=(r,f)=>{r.f=f;R.push(r);r.last=ready+JSON.stringify(r.val());setTimeout(()=>R.includes(r)&&f(r.get()),0);return()=>{const i=R.indexOf(r);if(i>=0)R.splice(i,1)}};
function doc(p){return{path:p,id:p.split('/').pop(),get:async()=>snap(p.split('/').pop(),p),set:d=>send([{t:'set',p,d}]),update:d=>send([{t:'up',p,d}]),delete:()=>send([{t:'del',p}]),onSnapshot:f=>listen({val:()=>D[p]||null,get:()=>snap(p.split('/').pop(),p)},f)}}
function col(p,w=[],o,l){const q=()=>{let k=Object.keys(D).filter(x=>x.startsWith(p+'/')&&!x.slice(p.length+1).includes('/')).filter(x=>w.every(([f,op,v])=>op==='>'?D[x][f]>v:op==='array-contains'?(D[x][f]||[]).includes(v):op==='in'?v.includes(D[x][f]):D[x][f]===v));if(o)k=k.sort((a,b)=>(D[a][o[0]]-D[b][o[0]])*(o[1]==='desc'?-1:1));else k.sort();if(l)k=k.slice(0,l);return k};
 const get=()=>({docs:q().map(x=>snap(x.split('/').pop(),x))});
 return{doc:()=>({id:Math.random().toString(36).slice(2,12)}),where:(a,b,c)=>col(p,[...w,[a,b,c]],o,l),orderBy:(a,b)=>col(p,w,[a,b],l),limit:n=>col(p,w,o,n),get:async()=>get(),onSnapshot:f=>listen({val:()=>q().map(x=>[x,D[x]]),get},f)}}
const fs={doc,collection:p=>col(p),batch:()=>{const ops=[];return{set:(r,d)=>ops.push({t:'set',p:r.path,d}),update:(r,d)=>ops.push({t:'up',p:r.path,d}),delete:r=>ops.push({t:'del',p:r.path}),commit:()=>send(ops)}},enablePersistence:async()=>{}};
const mk=main=>{let cur=null,cb=null;const s=u=>{cur=u;if(main)localStorage.setItem('fakeauth',JSON.stringify(u));cb&&cb(u);return{user:u}},call=async(op,m,p)=>{const r=await window.__auth(op,m,p);if(r.code)throw Object.assign(Error(r.code),{code:r.code});return s({uid:r.uid,email:m,providerData:[{providerId:'password'}]})};
 return{get currentUser(){return cur&&{getIdToken:async()=>'id-'+cur.uid}},onAuthStateChanged:f=>{cb=f;cur=JSON.parse(localStorage.getItem('fakeauth')||'null');setTimeout(()=>f(cur),0)},signOut:async()=>s(null),signInWithEmailAndPassword:(m,p)=>call('in',m,p),createUserWithEmailAndPassword:(m,p)=>call('new',m,p),signInWithPopup:async()=>s({uid:window.__g?.uid||'OWN',email:window.__g?.email||'o@x',displayName:window.__g?.name||'عبدالعزيز',providerData:[{providerId:'google.com'}]})}};
const main=mk(1),auth=()=>main;auth.GoogleAuthProvider=function(){this.setCustomParameters=()=>{}};
const firestore=()=>fs;firestore.FieldValue={arrayUnion:(...a)=>({__u:a})};
window.firebase={initializeApp:(c,n)=>{const a=mk();return{auth:()=>a,delete:()=>{}}},auth,firestore}})();
