// Reconstructed November 2026. Not the original session code.
// Node >=20; no external dependencies.
import {mkdirSync,writeFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
function runReproduction(){
  const checks=[], data={};
  const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
  const record=(id,cases,detail)=>checks.push({id,cases,result:"PASS",detail});
  const near=(a,b,t=1e-10)=>Math.abs(a-b)<t;
  function parity(x){let p=0;while(x){p^=x&1;x>>>=1}return p}
  function wt(x){let p=0;while(x){p+=x&1;x>>>=1}return p}
  function span(xs){let a=new Set([0]);for(const x of xs)for(const y of [...a])a.add(x^y);return a}
  function* product(n,k,p=[]){if(!k){yield p;return}for(let i=0;i<n;i++)yield* product(n,k-1,[...p,i])}
  function* compositions(n,k,min=1,p=[]){if(k===1){if(n>=min)yield [...p,n];return}for(let i=min;i<=n-min*(k-1);i++)yield* compositions(n-i,k-1,min,[...p,i])}
  function choose(n,k){if(k<0||k>n)return 0;let r=1;for(let i=1;i<=k;i++)r=r*(n-i+1)/i;return Math.round(r)}
  let cases=0;
  for(const u of product(3,4)){
    const delta=u[0]+u[3]-u[1]-u[2];let found=false;
    for(let p=-4;p<=4;p++)for(let q=-4;q<=4;q++){
      let z=u.map((v,j)=>v+p*(j&1)+q*(j>>1));let best=Math.max(...z);
      for(let j=0;j<4;j++)if(z[j]>=z[j^1]&&z[j]>=z[j^2]&&z[j]<best)found=true;
      cases++;
    }
    assert(found===(delta!==0),"II mixed difference");
  }
  record("II-two-bit-equilibrium",cases,"All ternary utility tables, integer additive tilts -4..4; tests two-bit claim only.");
  cases=0;let extrema=[1,0];
  for(const c of compositions(8,4,0)){
    let R=1-Math.max(...c)/8;if(!R)continue;
    let D=0;
    for(let a=0;a<4;a++){let one=c.reduce((v,n,x)=>v+n*parity(a&x),0);D+=Math.min(one,8-one)/32}
    assert(D+1e-10>=3*R/8&&D<=R/2+1e-10,"IV parity bound");
    extrema=[Math.min(extrema[0],D/R),Math.max(extrema[1],D/R)];cases++;
  }
  record("IV-parity-risk",cases,"All distributions with denominator 8 on F2^2; average includes zero mask; ratios "+extrema.join(", "));
  cases=0;const fingerprints=[];
  for(let n=1;n<=8;n++)for(let b=0;b<=n;b++){
    let count=0;for(let x=0;x<2**n;x++)if(x+2**b<2**n||x-2**b>=0)count++;
    assert(count/2**n>=1-2**(b-n),"VII collision bound");cases++;
    fingerprints.push([n,b,count/2**n]);
  }
  record("VII-public-fingerprints",cases,"Projection archive; explicit collision attack. Does not prove arbitrary adaptive secrecy theorem.");
  data.fingerprint_collision=fingerprints;
  cases=0;const dist=[new Map(),new Map(),new Map()];let noise=0;
  for(const rows of product(4,3)){
    const ker=[];for(let h=1;h<8;h++){let y=0;for(let i=0;i<3;i++)if((h>>i)&1)y^=rows[i];if(!y)ker.push(h)}
    assert(ker.length>=1,"X kernel");let h=ker[0];
    for(let z=0;z<8;z++){noise+=!parity(h&z);cases++}
    for(let a=1;a<4;a++){let z=rows.reduce((s,row,i)=>s|(parity(row&a)<<i),0);assert(!parity(h&z),"X false negative");let key=h+":"+z;dist[a-1].set(key,(dist[a-1].get(key)||0)+1);cases++}
  }
  const sig=m=>JSON.stringify([...m].sort());
  assert(noise===256&&dist.every(m=>sig(m)===sig(dist[0])),"X invariance");
  record("X-detection",cases,"64 matrices, 512 null and 192 alternative outcomes; false positive 1/2, false negative 0, identical (archive,Z) laws for three nonzero hypotheses.");
  data.detection={matrices:64,nullCases:512,alternativeCases:192,falsePositive:noise/512,falseNegative:0,identicalHypothesisLaws:true};
  cases=0;for(let m=1;m<=20;m++){let S=Array.from({length:m},(_,j)=>(j+.5)/m);let Q=[0,1,...S];let d=(x,y)=>Math.min(Math.abs(x-y),Math.min(...S.map(s=>Math.abs(x-s)))+Math.min(...S.map(s=>Math.abs(y-s))));let diam=Math.max(...Q.flatMap(x=>Q.map(y=>d(x,y))));assert(near(diam,1/m),"XII interval");cases++}
  record("XII-interval-quotient",cases,"Equally spaced midpoints on [0,1], quotient distance between endpoints; general metric theorem not checked.");
  cases=0;for(let m=2;m<=20;m++)for(let d=0;d<m;d++)for(let k=0;k<=m;k++){let q=choose(d,k)/choose(m,k);assert(q>=0&&q<=1&&near(q,k>d?0:(k===0?1:choose(d,k-1)/choose(m,k-1)*(d-k+1)/(m-k+1))),"XIV hypergeometric");cases++}
  record("XIV-polynomial-hit-count",cases,"Combinatorial miss probability for d exceptional points; assumes polynomial zero-set bound and feasible perturbation.");
  cases=0;const refs=[];
  for(let s=1;s<=3;s++)for(let m=1;m<=5;m++)for(const L0 of product(2**s-1,m)){
    const L=L0.map(x=>x+1), all=(1<<m)-1;
    const evalL=q=>L.reduce((z,l,i)=>z|(parity(l&q)<<i),0);
    const D=Math.min(...Array.from({length:2**s},(_,q)=>wt(all^evalL(q))));
    for(let t=0;t<=2;t++){
      const reachable=[new Set(),new Set()];
      for(let c=0;c<=1;c++)for(let q=0;q<2**s;q++)for(let e=0;e<=all;e++)if(wt(e)<=t)reachable[c].add(evalL(q)^(c?all:0)^e);
      assert(![...reachable[0]].some(x=>reachable[1].has(x))===(D>=2*t+1),"XV distance");cases++;
    }
    if(s===2&&m===3&&new Set(L).size===3)refs.push(D);
  }
  record("XV-reference-distance",cases,"Exhaustive nonzero sensitivity rows, s<=3, m<=5, t<=2; exact disjoint Hamming balls.");
  const opt=[];
  for(let s=2;s<=4;s++)for(let t=0;t<=3;t++){
    const n=2**s-1;let answer=null;
    const start=Math.ceil((2*t+1)*n/(2**(s-1)-1));
    // Full compositions are cheap for s<=3; s=4 t>0 intentionally not exhaustively searched.
    if(s===4&&t>0){opt.push([s,t,null,start]);continue}
    for(let m=start;m<=Math.min(start+12,21);m++){
      let found=false;
      for(const c of compositions(m,n,0)){
        let D=m;
        for(let v=1;v<=n;v++){let w=0;for(let j=1;j<=n;j++)if(!parity(v&j))w+=c[j-1];D=Math.min(D,w);if(D<2*t+1)break}
        if(D>=2*t+1){found=true;break}
      }
      if(found){answer=m;break}
    }
    opt.push([s,t,answer,start]);
  }
  assert(JSON.stringify(opt.filter(x=>x[0]===2).map(x=>x[2]))==="[3,9,15,21]","XV s2 counts");
  assert(JSON.stringify(opt.filter(x=>x[0]===3).map(x=>x[2]))==="[3,7,13,17]","XV s3 counts");
  record("XV-nonadaptive-design",9,"Exact multiplicity enumeration s=2,3 t=0..3; s=4,t=0; remaining s=4 values not reproduced.");
  data.reference_design=opt;
  function rankError(r,k){
    let a=Array(r+1).fill(0);a[0]=1;
    for(let j=0;j<k-1;j++){let b=Array(r+1).fill(0);for(let d=0;d<=r;d++){let p=2**(d-r);b[d]+=a[d]*p;if(d<r)b[d+1]+=a[d]*(1-p)}a=b}
    return .5*(1-a.reduce((v,p,d)=>v+p*2**(d-r),0));
  }
  const originalAffine=[[0,29.972,30.483,30.516],[1,18.776,19.441,19.484],[3,5.546,5.851,5.871],[6,.727,.772,.775],[7,.365,.388,.389]];
  data.affine_original=originalAffine; data.affine_recomputed=originalAffine.map(([e])=>[e,...[4,8,16].map(r=>100*rankError(r,r+e))]);
  cases=0;let models=0;
  for(let m=2;m<=4;m++)for(let r=1;r<m;r++){
    const U=new Map();
    for(const basis of product(2**m,r)){
      const a=[...span(basis)].sort((x,y)=>x-y);
      if(a.length===2**r&&!a.includes(2**m-1))U.set(a.join(","),a);
    }
    for(let k=1;k<=3;k++){
      let n=0,miss=0;const worlds=new Map();
      for(const u of U.values())for(let c=0;c<=1;c++)for(const idx of product(u.length,k)){
        const y=idx.map(i=>u[i]^(c?(2**m-1):0));
        const h=[...span(y.map(z=>z^y[0]))].map(z=>z^y[0]);
        assert(!(h.includes(c?0:2**m-1)),"XVI false certificate");
        miss+=!h.includes(c?(2**m-1):0);n++;cases++;
        let key=y.join(",");let a=worlds.get(key)||[0,0];a[c]++;worlds.set(key,a);
      }
      const bayes=[...worlds.values()].reduce((v,a)=>v+Math.min(...a),0)/n;
      assert(near(miss/(2*n),rankError(r,k))&&near(bayes,rankError(r,k)),"XVI minimax");models++;
    }
  }
  record("XVI-affine-minimax",cases,"Exact finite world counts and uniform-prior Bayes risk, "+models+" configurations; rank recurrence checked.");
  function P(n,r){let q=Math.floor(n/r),j=n%r;return q**(r-j)*(q+1)**j}
  cases=0;for(let n=1;n<=16;n++)for(let r=1;r<=n;r++){let max=Math.max(...[...compositions(n,r)].map(x=>x.reduce((a,b)=>a*b,1)));assert(max===P(n,r),"XVII partitions");cases++}
  record("XVII-balanced-pathways",cases,"All positive compositions n<=16; maximizer balanced. Not a check of mixing theorem.");
  data.pathways=[1,2,4,5,10,20].map(r=>[r,2**r*P(20,r)]);
  data.instrument_bootstrap=[1,2,4,6,7].map(d=>[d,64*4**d+(10-d)*3+1,4**10]);
  cases=0;
  // Exhaustive first-positive coverage: uniform hidden (sequence,instrument).
  for(let A=2;A<=3;A++)for(let r=1;r<=3;r++)for(let K=1;K<=3;K++)for(let d=1;d<=r;d++){
    const worlds=[...product(A,r)].flatMap(x=>Array.from({length:K},(_,i)=>({x,i})));
    const full=[...product(A,r)].map(p=>worlds.filter(w=>p.every((v,i)=>w.x[i]===v)).length);
    const inst=[...product(A,d)].flatMap(p=>Array.from({length:K},(_,j)=>worlds.filter(w=>w.i===j&&p.every((v,i)=>w.x[i]===v)).length));
    assert(Math.max(...full,...inst)*Math.min(A**r,K*A**d)===worlds.length,"XVIII cover");cases++;
  }
  record("XVIII-first-signal",cases,"Exhaustive query coverage cardinalities; confirms first-signal bound's counting argument, not full adaptive identification.");
  function weighted(A,r,c){let s=0;for(let j=1;j<=r;j++)s+=(A-1)*Math.min(...c.map((v,i)=>i+1>=j?v*A**(i+1-j):Infinity));return s}
  function decision(A,r,c){
    const leaves=[...product(A,r)], N=leaves.length, queries=[];
    for(let d=1;d<=r;d++)if(Number.isFinite(c[d-1]))for(const p of product(A,d)){
      let mask=0;for(let i=0;i<N;i++)if(p.every((v,j)=>leaves[i][j]===v))mask|=1<<i;queries.push([mask,c[d-1]]);
    }
    let states=0;const memo=new Map();
    function rec(mask){if(wt(mask)<=1)return 0;if(memo.has(mask))return memo.get(mask);states++;let best=Infinity;for(const [q,cost] of queries){let y=mask&q,n=mask&~q;if(y&&n)best=Math.min(best,cost+Math.max(rec(y),rec(n)))}memo.set(mask,best);return best}
    return [rec((1<<N)-1),states];
  }
  cases=0;let ds=0;
  for(const [A,r] of [[2,2],[2,3],[2,4],[3,2]])for(const c of product(3,r)){
    let costs=c.map(x=>[1,3,9][x]);let [answer,s]=decision(A,r,costs);ds+=s;assert(answer===weighted(A,r,costs),"XIX weighted");cases++;
  }
  record("XIX-weighted-minimax",cases,"Independent memoized minimax over all informative prefix queries; "+ds+" nonterminal decision states.");
  data.weighted_examples=[[1,1,1,1],[100,1,1,1],[1,100,1,1],[1,2,4,8],[10,10,10,1]].map(c=>[...c,weighted(2,4,c)]);
  const G=p=>[(2*p-1)**2,(Math.abs(2*p-1)+(2*p-1)**4)/2];
  const initial=G(.8125),ends=[G(.8),G(.825)],mean=initial.map((_,i)=>(ends[0][i]+ends[1][i])/2),h0=Math.min(...initial),h1=(Math.min(...ends[0])+Math.min(...ends[1]))/2;
  assert(mean.every((v,i)=>v>initial[i])&&h1<h0,"epistemic switch");
  record("normative-switch",1,"Both proper-score value functions improve in expectation; pointwise minimum decreases.");
  data.score_switch=[.5,.55,.6,.65,.7,.75,.8,.8125,.825,.85,.9,.95,1].map(p=>[p,...G(p),Math.min(...G(p))]);
  data.score_switch_example={prior:initial,expected:mean,effectivePrior:h0,effectiveExpected:h1};
  const A=[[0,1/6],[.5,2/3],[1,1/6]],B=[[.2,.5],[.8,.5]],mix=[...A.map(([p,w])=>[p,w/2]),...B.map(([p,w])=>[p,w/2])],C=mix.map(([p,w])=>[.025+.95*p,w]);
  const call=(D,t)=>D.reduce((a,[p,w])=>a+w*Math.max(p-t,0),0);
  data.posterior_thresholds=[0,.025,.2,.215,.5,.785,.8,.9,.975,1].map(t=>[t,call(A,t),call(B,t),call(C,t),call(mix,t)]);
  assert(data.posterior_thresholds.every(x=>x[3]<=x[4]+1e-10),"posterior mixture");
  assert(data.posterior_thresholds.some(x=>x[3]>x[1]+1e-10)&&data.posterior_thresholds.some(x=>x[3]>x[2]+1e-10),"posterior incomparable");
  record("posterior-garbling",10,"C is contracted A/B posterior mixture, dominated by mixture but not individually by A or B.");
  data.pressure_decay=[1,2,4,8,16,32].map(R=>[R,1/R,R**(-4/3),R**(-2)]);
  const powers=[[1,.5],[1,1],[1,1.5],[1.75,.75]];
  data.young_exponents=powers.map(([a,b])=>[a,b,2*a/(2-b)]);
  assert(near(data.young_exponents[0][2],4/3)&&near(data.young_exponents[1][2],2),"Young exponents");
  record("pressure-absorption",4,"Checks algebraic exponents only, conditional on stated localized PDE inequalities.");
  const ss=[.75,1,1.25],sqrt=Math.sqrt(2);let sums=[0,0,0],last=0;data.fourier_norm=[];
  for(const M of [16,64,256,1024,2048]){
    for(let k=-M;k<=M;k++)for(let l=-M;l<=M;l++){
      if(Math.max(Math.abs(k),Math.abs(l))<=last)continue;
      const b=l-k,norm=b*b-2*k*k,inv=(b-sqrt*k)/norm,w=1+k*k+l*l,base=inv*inv/(4*Math.PI*Math.PI);
      for(let j=0;j<ss.length;j++)sums[j]+=base*w**(-ss[j]);
    }
    data.fourier_norm.push([M,...sums.map(Math.sqrt)]);last=M;
  }
  const old=[[16,1.879556,1.231142,.867106],[64,2.663359,1.463795,.929946],[256,4.252833,1.758479,.975243],[1024,6.43638,1.995183,.993208],[2048,6.87581,2.03138,.995045]];
  data.fourier_reported=old;
  const discrepancy=Math.max(...data.fourier_norm.flatMap((r,i)=>r.slice(1).map((v,j)=>Math.abs(v-old[i][j+1]))));
  assert(discrepancy<.00015,"Fourier published values differ");
  record("fourier-truncation",(4097**2)-1,"Numerical stable algebraic conjugate evaluation; max absolute error vs archived rounded values "+discrepancy.toExponential(4)+". Does not prove endpoint divergence.");
  return {checks,data};
}
const result=runReproduction();
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
mkdirSync(root+'/data',{recursive:true});
writeFileSync(root+'/data/reproduction-results.json',JSON.stringify(result,null,2)+'\n');
for(const row of result.checks)console.log(row.id,row.cases,row.result,row.detail);
