const fs=require('node:fs'),assert=require('node:assert/strict'),vm=require('node:vm')
const html=fs.readFileSync(__dirname+'/Lab.html','utf8')
let fields={};for(const m of html.matchAll(/id="(\w+)"/g))fields[m[1]]={};
const ctx=vm.createContext({document:{getElementById:id=>fields[id],addEventListener(){}}})
vm.runInContext(html.split('<script>')[1].split('</script>')[0],ctx)
const {study,gcd}=ctx
function sieve(n){
 const arr=new Array(n+1).fill(1n)
 for(let k=2;k<=n;k++)if(arr[k]===1n)for(let j=k;j<=n;j+=k)arr[j]*=BigInt(k)
 return arr
}
const rad=sieve(300**2)
let pairs=0,hits=0,loss=0
for(let u=1;u<=100;u++)for(let v=1;v<=100;v++){
 if(gcd(u,v)!==1)continue
 for(const [p,q] of [[1,5],[1,10],[1,100],[2,3]]){
  const r=study(u,v,p,q),{a,b,c,x,A,B,C,R,S,tests}=r
  assert(a%2&&x%2&&gcd(A,B)===1&&A+B===C&&C===x*x)
  assert.equal((x-a)/2,b);assert.equal((x+a)/2,c)
  assert.equal(rad[a]*rad[b]*rad[c],R);assert.equal(rad[A]*rad[B]*rad[C],S)
  if(tests[0].hit){hits++;assert(tests[2].hit);if(!tests[1].hit)loss++}
 }
 pairs++
}
assert.throws(()=>study(12,18,1,5));assert.throws(()=>study(0,1,1,5))
for(let k=0;k<=3;k++){fields['preset'+k].onclick();assert(!fields.result.hidden);assert(fields.plot.innerHTML.includes('<rect'))}
fields.preset0.onclick();assert.equal(fields.total.textContent,81);assert(fields.tests.innerHTML.includes('1/11'))
assert.deepEqual(Array.from(study(1,80,1,5).tests,t=>t.hit),[true,false,true])
assert.deepEqual(Array.from(study(63,1,1,10).tests,t=>t.hit),[true,false,true])
fields.swap.onclick();assert(fields.order.textContent.includes('swapped'))
assert.equal(study(169,343,1,5).S,182n*285n)
console.log({orderedPairs:pairs,comparisons:pairs*4,sourceHits:hits,lostAtSameMargin:loss})
