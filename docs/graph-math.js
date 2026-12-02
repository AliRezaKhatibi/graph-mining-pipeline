(function(root){
"use strict";
function graph(n,edges,directed=false){if(!Number.isInteger(n)||n<1||n>40)throw Error("Invalid graph size");const seen=new Set(),out=[];for(let [u,v] of edges){if(!Number.isInteger(u)||!Number.isInteger(v)||u<0||v<0||u>=n||v>=n||u===v)throw Error("Invalid simple edge");if(!directed&&u>v)[u,v]=[v,u];const k=u+","+v;if(!seen.has(k)){seen.add(k);out.push([u,v])}}return {n,edges:out,directed}}
function rng(seed){let s=seed>>>0;return ()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296}}
function family(name,n,seed=42,p=.25){let e=[];const random=rng(seed);
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
const yes=name==="complete"||(name==="path"&&j===i+1)||(name==="cycle"&&(j===i+1||i===0&&j===n-1))||(name==="star"&&i===0)||(name==="bipartite"&&i<Math.floor(n/2)&&j>=Math.floor(n/2))||(name==="tree"&&i===Math.floor((j-1)/2))||(name==="grid"&&(j===i+1&&i%Math.ceil(Math.sqrt(n))!==Math.ceil(Math.sqrt(n))-1||j-i===Math.ceil(Math.sqrt(n))))||(name==="random"&&random()<p)||(name==="blocks"&&random()<((i<Math.floor(n/2))===(j<Math.floor(n/2))?Math.min(1,p+.45):p*.15))||(name==="dag"&&random()<p);
if(yes)e.push([i,j]);}
return graph(n,e,name==="dag")}
function adjacency(g){const a=Array.from({length:g.n},()=>Array(g.n).fill(0));for(const [u,v] of g.edges){a[u][v]=1;if(!g.directed)a[v][u]=1}return a}
function traverse(g,start,mode="bfs"){if(start<0||start>=g.n)throw Error("Invalid source");const a=adjacency(g),order=[],parent=Array(g.n).fill(-1),distance=Array(g.n).fill(-1);distance[start]=0;
if(mode==="dfs"){function visit(u){order.push(u);for(let v=0;v<g.n;v++)if(a[u][v]&&distance[v]<0){parent[v]=u;distance[v]=distance[u]+1;visit(v)}}visit(start)}
else{const q=[start];for(let i=0;i<q.length;i++){const u=q[i];order.push(u);for(let v=0;v<g.n;v++)if(a[u][v]&&distance[v]<0){parent[v]=u;distance[v]=distance[u]+1;q.push(v)}}}return {order,parent,distance}}
function metrics(g){const a=adjacency(g),degrees=a.map(row=>row.reduce((x,y)=>x+y,0)),weak=graph(g.n,g.edges),seen=new Set();let components=0;for(let u=0;u<g.n;u++)if(!seen.has(u)){components++;traverse(weak,u).order.forEach(v=>seen.add(v))}let triangles=0;if(!g.directed)for(let i=0;i<g.n;i++)for(let j=i+1;j<g.n;j++)for(let k=j+1;k<g.n;k++)if(a[i][j]&&a[i][k]&&a[j][k])triangles++;
return {degrees,components,density:g.n===1?0:g.edges.length*(g.directed?1:2)/(g.n*(g.n-1)),triangles:g.directed?null:triangles}}
const api={graph,family,adjacency,traverse,metrics};if(typeof module!=="undefined"&&module.exports)module.exports=api;else root.GraphMath=api
})(typeof globalThis!=="undefined"?globalThis:this);
