// Check every numeric value with explicit tolerance; counts and structure must match exactly.
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const [a,b]=process.argv.slice(2).map(p=>JSON.parse(readFileSync(p,'utf8')));
let count=0;
function compare(x,y,path){
 if(typeof x==='number'&&typeof y==='number'){
   const tol=Number.isInteger(x)&&Number.isInteger(y)?0:1e-10*Math.max(1,Math.abs(x),Math.abs(y));
   assert(Math.abs(x-y)<=tol,`${path}: ${x} differs from ${y}`);
   count++;return;
 }
 if(Array.isArray(x)){assert(Array.isArray(y)&&x.length===y.length,path);x.forEach((v,i)=>compare(v,y[i],path+'/'+i));return}
 if(x!==null&&typeof x==='object'){
   assert(y!==null&&typeof y==='object'&&!Array.isArray(y),path);
   assert.deepEqual(Object.keys(x).sort(),Object.keys(y).sort(),path);
   for(const k of Object.keys(x))compare(x[k],y[k],path+'/'+k);return
 }
 assert.equal(x,y,path)
}
compare(a,b,'root');console.log('Snapshot comparison passed:',count,'numeric values');
