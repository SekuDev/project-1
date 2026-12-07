import {readdirSync} from 'node:fs'; import {execFileSync} from 'node:child_process';
for(const file of readdirSync('tests').filter(x=>x.endsWith('.test.mjs'))) execFileSync(process.execPath,['tests/'+file],{stdio:'inherit'});
