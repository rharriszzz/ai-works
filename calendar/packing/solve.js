'use strict';
// All lengths are whole numbers, sorted largest first. A term's bit mask
// chooses squares whose sides must fit in a single span.
function costs(s){
  const sums=new Int32Array(1<<s.length);
  for(let i=1;i<sums.length;i++){
    const bit=i&-i;
    sums[i]=sums[i^bit]+s[31-Math.clz32(bit)];
  }
  const base=Math.max(sums[3],sums[28],sums[50]);
  return catalog[s.length].map(row=>{
    let result=base;
    for(const mask of row[0])result=Math.max(result,sums[mask]);
    return result;
  });
}

// Make a fresh placement by pushing each square left and down as far as
// the strategy's directed separation constraints allow.
function place(s,id){
  const n=s.length, bits=catalog[n][id][1];
  const pos=[Array(n).fill(0),Array(n).fill(0)];
  const edges=[];
  let k=0;
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
    const value=parseInt(bits[k++],16);
    if(value&1)edges.push([0,i,j]);
    if(value&2)edges.push([0,j,i]);
    if(value&4)edges.push([1,i,j]);
    if(value&8)edges.push([1,j,i]);
  }
  for(let step=0;step<n;step++){
    let changed=false;
    for(const [axis,from,to] of edges){
      const end=pos[axis][from]+s[from];
      if(end>pos[axis][to]){pos[axis][to]=end;changed=true}
    }
    if(!changed)break;
    if(step===n-1)throw Error('Cyclic packing order');
  }
  return s.map((side,i)=>[pos[0][i],pos[1][i],side]);
}
