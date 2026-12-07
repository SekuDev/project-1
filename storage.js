import {blank,validate} from './engine.js';
let db;
async function open(){if(db)return db;db=await new Promise((resolve,reject)=>{let r=indexedDB.open('pitaka-finance',1);r.onupgradeneeded=()=>r.result.createObjectStore('data');r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error)});return db}
export async function load(){let d=await open();return new Promise((resolve,reject)=>{let r=d.transaction('data').objectStore('data').get('state');r.onsuccess=()=>{try{resolve(r.result?validate(r.result):blank())}catch(e){reject(e)}};r.onerror=()=>reject(r.error)})}
export async function save(s){validate(s);let d=await open();return new Promise((resolve,reject)=>{let t=d.transaction('data','readwrite');t.objectStore('data').put(structuredClone(s),'state');t.oncomplete=resolve;t.onerror=()=>reject(t.error);t.onabort=()=>reject(t.error||Error('Storage transaction aborted.'))})}
