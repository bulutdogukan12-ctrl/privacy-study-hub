import type {StudyProgress} from './types';
import {backupOf,parseBackup} from './engine';
let database:Promise<IDBDatabase>|undefined;
function db(){return database??=new Promise<IDBDatabase>((resolve,reject)=>{const r=indexedDB.open('cippe-study',1);r.onupgradeneeded=()=>r.result.createObjectStore('state');r.onsuccess=()=>resolve(r.result);r.onerror=()=>reject(r.error);});}
export async function loadProgress():Promise<StudyProgress|null>{const d=await db();return new Promise((resolve,reject)=>{const t=d.transaction('state','readonly'),r=t.objectStore('state').get('progress');r.onsuccess=()=>{try{resolve(r.result?parseBackup(backupOf(r.result)):null);}catch(e){reject(e);}};r.onerror=()=>reject(r.error);});}
let queue=Promise.resolve();
export function saveProgress(p:StudyProgress){const write=async()=>{const d=await db();await new Promise<void>((resolve,reject)=>{const t=d.transaction('state','readwrite');t.objectStore('state').put(p,'progress');t.oncomplete=()=>resolve();t.onerror=()=>reject(t.error);t.onabort=()=>reject(t.error);});};const pending=queue.then(write,write);queue=pending.catch(()=>{});return pending;}
