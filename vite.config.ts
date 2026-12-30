import {defineConfig, type Plugin} from 'vite';
import {createReadStream, statSync} from 'node:fs';
import {resolve} from 'node:path';
function personalDocuments():Plugin {
 const serve=(server:any)=>{server.middlewares.use((req:any,res:any,next:any)=>{
  if(req.url==='/personal/practice.json'||req.url==='/personal/index.json'){
   res.writeHead(200,{'Content-Type':'application/json','Cache-Control':'private, no-store','Cross-Origin-Resource-Policy':'same-origin'})
   createReadStream(resolve('.private/documents',req.url==='/personal/index.json'?'index.json':'practice.json')).on('error',()=>res.end()).pipe(res)
   return
  }
  const match=/^\/personal\/(gdpr|book|officialmock|bok)\.pdf$/.exec((req.url??'').split('?')[0]);
  if(!match)return next();
  const path=resolve('.private/documents',`${match[1]}.pdf`);
  try {
   const size=statSync(path).size; const range=/^bytes=(\d+)-(\d*)$/.exec(req.headers.range??'');
   const start=range?Number(range[1]):0,end=range&&range[2]?Math.min(Number(range[2]),size-1):size-1;
   if(start>end||start>=size){res.writeHead(416,{'Content-Range':`bytes */${size}`});res.end();return;}
   res.writeHead(range?206:200,{'Content-Type':'application/pdf','X-Content-Type-Options':'nosniff','Accept-Ranges':'bytes','Content-Length':end-start+1,...(range?{'Content-Range':`bytes ${start}-${end}/${size}`}:{})});
   if(req.method==='HEAD')res.end();else createReadStream(path,{start,end}).pipe(res);
  }catch{res.writeHead(404);res.end('Personal PDF not available on this device.');}
 });};
 return {name:'personal-documents',configureServer:serve,configurePreviewServer:serve};
}
export default defineConfig({plugins:[personalDocuments()],server:{host:'127.0.0.1'},preview:{host:'127.0.0.1'}});
