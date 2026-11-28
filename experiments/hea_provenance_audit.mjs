// Independent audit of the published summary table. Node >=20.
// Usage: node experiments/hea_provenance_audit.mjs [local CSV]
// Otherwise fetch the pinned public source; verify Git blob SHA before analysis.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const upstreamCommit='38b2f681e87272cd505c9b2671760fc3729756c2';
const csv=process.argv[2]?readFileSync(process.argv[2],'utf8'):await fetch(`https://raw.githubusercontent.com/lamm-mit/scienceclaw/${upstreamCommit}/categoryscienceclaw/HEA/hea_fcgr_summary_clean.csv`).then(r=>{if(!r.ok)throw Error(String(r.status));return r.text()});
const sha=createHash('sha1').update('blob '+Buffer.byteLength(csv)+'\0').update(csv).digest('hex');
if(sha!=='010dc7d497b92478838a7918bd6ce6e594761a50')throw Error('Input SHA mismatch: '+sha);
function audit(csv){
 function parse(l){let a=[],s="",q=false;for(let i=0;i<l.length;i++){let c=l[i];if(c==='"'){if(q&&l[i+1]==='"'){s+='"';i++}else q=!q}else if(c===','&&!q){a.push(s);s=""}else s+=c}a.push(s);return a}
 let [header,...lines]=csv.trim().split(/\r?\n/).map(parse);
 if(lines.some(r=>r.length!==header.length))throw Error("Malformed CSV");
 const rows=lines.map(r=>({id:r[0],phase:r[13],T:+r[7],R:+r[8],K:r[10]===""?null:+r[10],m:r[11]===""?null:+r[11],source:r[12].match(/10\.\d{4,9}\/[^\s]+/)?.[0]??r[12]}));
 const complete=rows.filter(r=>r.K!==null&&r.m!==null);
 const median=x=>{x=x.slice().sort((a,b)=>a-b);return x.length?(x[Math.floor((x.length-1)/2)]+x[Math.floor(x.length/2)])/2:null};
 function stats(x){const g={};for(const phase of ["FCC","FCC+BCC","BCC"]){const a=x.filter(r=>r.phase===phase);g[phase]={n:a.length,studies:[...new Set(a.map(r=>r.source))].sort(),medianK:median(a.filter(r=>r.K!==null).map(r=>r.K)),medianM:median(a.filter(r=>r.m!==null).map(r=>r.m))};}return g;}
 function gate(x){let g=stats(x),a=g.FCC,b=g["FCC+BCC"];const ratioK=a.n&&b.n?b.medianK/a.medianK:null,ratioM=a.n&&b.n?b.medianM/a.medianM:null;return {groups:g,ratioK,ratioM,pass:ratioK===null?null:ratioK>1&&ratioM>=1.5};}
 const base=gate(complete);
 const matched=[0.1,0.3,0.4,0.7].map(R=>({R,T:293,...gate(complete.filter(r=>r.T===293&&r.R===R))}));
 const refs=[...new Set(complete.map(r=>r.source))].sort();
 const leaveOne=refs.map(s=>({excluded:s,...gate(complete.filter(r=>r.source!==s))}));
 const sourcePhase=refs.map(s=>({source:s,phases:[...new Set(complete.filter(r=>r.source===s).map(r=>r.phase))],n:complete.filter(r=>r.source===s).length}));
 const dualSource=base.groups["FCC+BCC"].studies[0];
 const alias=complete.every(r=>Number(r.phase==="FCC+BCC")===Number(r.source===dualSource));
 const model=(r,beta)=>beta*Number(r.phase==="FCC+BCC")+(r.source===dualSource?10-beta:2)+r.R;
 const opposite=complete.map(r=>Math.abs(model(r,100)-model(r,-100)));
 const low=matched.find(x=>x.R===.1),high=matched.find(x=>x.R===.7);
 if(rows.length!==22||complete.length!==15||!alias||base.pass!==true||low.pass!==false||high.pass!==true||Math.max(...opposite)>1e-12)throw Error("Unexpected audit results");
 function genericFixedSchema(x){const records=x.map(r=>({type:"record",fields:{phase:r.phase,K:r.K,m:r.m,source:r.source,T:r.T,R:r.R}}));return gate(records.map(r=>r.fields))}
 const representationInvariant=JSON.stringify(genericFixedSchema(complete))===JSON.stringify(base);
 if(!representationInvariant)throw Error("Representation replay mismatch");
 const atK=20,K0=18,mA=3.5,mB=4.15;
 const ratio=(qA,qB)=>(qB/qA)*(atK/K0)**(mB-mA);
 const rateReversal=[{rateA_at_K0:1e-6,rateB_at_K0:1e-8,ratioBtoA:ratio(1e-6,1e-8)},{rateA_at_K0:1e-6,rateB_at_K0:1e-4,ratioBtoA:ratio(1e-6,1e-4)}];
 if(!(rateReversal[0].ratioBtoA<1&&rateReversal[1].ratioBtoA>1))throw Error("Rate reversal failed");
 // Objectwise Kan residual for a unary schema: old X only, added P copies
 // each pointing to X by a projection, no arrows X -> P. All P are tagged copies.
 const residualInflation=[1,2,5,20].map(k=>({copies:k,oldCardinality:15,newResidual:k*15,independentInformationBits:0}));
 return {rows:rows.length,complete:complete.length,base,allSlope:stats(rows.filter(r=>r.m!==null)),matched,sourcePhase,leaveOne,alias:{dualSource,exact:alias,maxDifferenceOppositePhaseEffects:Math.max(...opposite)},representationInvariant,rateReversal,residualInflation};
}
console.log(JSON.stringify({upstreamCommit,sourceBlob:sha,...audit(csv)},null,2));
