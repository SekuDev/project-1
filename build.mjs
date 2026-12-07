import {cp, mkdir, rm, writeFile} from 'node:fs/promises';
const files=['index.html','app.js','engine.js','planning.js','storage.js','studio.js','opus.js','landing.js','style.css','signature.css','landing.css','sw.js','manifest.webmanifest','assets'];
await rm('dist',{recursive:true,force:true}); await mkdir('dist');
for(const file of files) await cp(file,`dist/${file}`,{recursive:true});
await writeFile('dist/_headers',`/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: DENY\n  Referrer-Policy: no-referrer\n  Permissions-Policy: camera=(self), microphone=(), geolocation=()\n  Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; connect-src 'self' https://towvtrjehzjmoljjexcg.supabase.co; worker-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'\n/sw.js\n  Cache-Control: no-cache\n/index.html\n  Cache-Control: no-cache\n/\n  Cache-Control: no-cache\n`);
console.log('Pitaka static assets ready in dist/');
