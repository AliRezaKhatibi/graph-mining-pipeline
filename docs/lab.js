"use strict";
const M=window.GraphMath,E=id=>document.getElementById(id),N=id=>Number(E(id).value);
let g,result,timer=null;
function stop(){if(timer!==null)clearInterval(timer);timer=null;E("play").textContent="Play";E("play").setAttribute("aria-pressed","false")}
function options(id,n,value){E(id).innerHTML=Array.from({length:n},(_,i)=>'<option value="'+i+'">'+i+'</option>').join("");E(id).value=Math.min(value,n-1)}
function rebuild(){stop();const n=N("n");g=M.family(E("family").value,n,Math.max(0,Math.min(4294967295,Math.trunc(N("seed")||0))),N("p"));for(const id of ["start","u","v"])options(id,n,N(id));E("editStatus").textContent="";search()}
function search(){stop();result=M.traverse(g,N("start"),E("mode").value);E("step").max=result.order.length;E("step").value=0;draw()}
function draw(){const n=g.n,t=N("step"),seen=new Set(result.order.slice(0,t)),current=result.order[t-1],stats=M.metrics(g),a=M.adjacency(g);
E("nv").textContent=n;E("pv").textContent=N("p").toFixed(2);E("sv").textContent=t+" / "+result.order.length;E("speedv").textContent=N("speed")+"×";
let p=Array.from({length:n},(_,i)=>[380+Math.min(270,150+n*5)*Math.cos(2*Math.PI*i/n-Math.PI/2),205+155*Math.sin(2*Math.PI*i/n-Math.PI/2)]);
if(E("family").value==="star")p=[[380,205],...Array.from({length:n-1},(_,i)=>[380+250*Math.cos(2*Math.PI*i/(n-1)),205+155*Math.sin(2*Math.PI*i/(n-1))])];
if(E("family").value==="grid"){const k=Math.ceil(Math.sqrt(n));p=Array.from({length:n},(_,i)=>[100+560*(i%k)/Math.max(1,k-1),45+320*Math.floor(i/k)/Math.max(1,Math.ceil(n/k)-1)])}
if(E("family").value==="bipartite"){const k=Math.floor(n/2);p=Array.from({length:n},(_,i)=>[i<k?215:545,42+326*(i<k?i/Math.max(1,k-1):(i-k)/Math.max(1,n-k-1))])}
let svg='<defs><marker id="arrow" markerWidth="7" markerHeight="7" refX="6" refY="3" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0L6 3L0 6Z" fill="var(--gold)"/></marker></defs>';
const rad=n>18?12:16;
for(const [u,v] of g.edges){let [x,y]=p[u],[X,Y]=p[v];const len=Math.hypot(X-x,Y-y),dx=(X-x)/len,dy=(Y-y)/len;const tree=(result.parent[v]===u&&seen.has(v)&&seen.has(u))||(!g.directed&&result.parent[u]===v&&seen.has(u)&&seen.has(v));svg+='<line x1="'+(x+dx*rad)+'" y1="'+(y+dy*rad)+'" x2="'+(X-dx*(rad+2))+'" y2="'+(Y-dy*(rad+2))+'" stroke="var(--'+(tree?'gold':'line')+')" stroke-width="'+(tree?3:1.5)+'" '+(g.directed?'marker-end="url(#arrow)"':'')+'/>'}
for(let i=0;i<n;i++){const [x,y]=p[i],color=i===current?"gold":seen.has(i)?"jade":"soft",ink=seen.has(i)?"bg":"ink";svg+='<g><circle cx="'+x+'" cy="'+y+'" r="'+rad+'" fill="var(--'+color+')" stroke="var(--jade)" stroke-width="1.5"/><text x="'+x+'" y="'+(y+4)+'" fill="var(--'+ink+')" text-anchor="middle" font-size="12" font-weight="700">'+i+'</text></g>'}
E("network").innerHTML=svg;
E("metrics").innerHTML=[["Vertices",n],["Edges",g.edges.length],["Density",stats.density.toFixed(3)],[g.directed?"Weak components":"Components",stats.components]].map(([k,v])=>'<div class="metric"><small>'+k+'</small><strong>'+v+'</strong></div>').join("");
E("order").innerHTML=result.order.map((u,i)=>'<span class="chip '+(i===t-1?'current':i<t?'visited':'')+'">'+u+'</span>').join("");
E("distances").innerHTML=Array.from({length:n},(_,u)=>'<span class="chip">'+u+': '+(seen.has(u)?result.distance[u]:'–')+'</span>').join("");
E("interpretation").textContent=(E("mode").value==="bfs"?"BFS shortest distance":"DFS tree depth")+" · "+t+" discovered · "+(current===undefined?"Ready to explore":"Current vertex "+current)+". Reachable vertices: "+result.order.length+".";
E("matrix").innerHTML='<table aria-label="Adjacency matrix"><thead><tr><th></th>'+a.map((_,i)=>'<th>'+i+'</th>').join("")+'</tr></thead><tbody>'+a.map((row,i)=>'<tr><th>'+i+'</th>'+row.map(v=>'<td class="'+(v?'on':'')+'">'+v+'</td>').join("")+'</tr>').join("")+'</tbody></table>';
const hist=Array(n).fill(0);stats.degrees.forEach(d=>hist[d]++);const max=Math.max(...hist,1),w=340/n;
E("degreeTitle").textContent=g.directed?"Out-degree distribution":"Degree distribution";
E("degree").innerHTML='<path d="M40 20V195H380" fill="none" stroke="var(--line)"/>'+hist.map((v,i)=>'<rect x="'+(40+i*w+1)+'" y="'+(195-165*v/max)+'" width="'+Math.max(1,w-2)+'" height="'+165*v/max+'" fill="var(--jade)"/>'+(i%Math.ceil(n/10)===0?'<text x="'+(40+(i+.5)*w)+'" y="214" font-size="10" text-anchor="middle" fill="var(--muted)">'+i+'</text>':'')+(v?'<text x="'+(40+(i+.5)*w)+'" y="'+(190-165*v/max)+'" font-size="10" text-anchor="middle" fill="var(--ink)">'+v+'</text>':'')).join("")+'<text x="210" y="234" fill="var(--muted)" text-anchor="middle" font-size="11">Degree</text>';
E("formula").textContent=g.directed?"Directed graph: total out-degree = "+stats.degrees.reduce((x,y)=>x+y,0)+" = m.":"Handshake lemma: Σ degree = "+stats.degrees.reduce((x,y)=>x+y,0)+" = 2m. Triangles: "+stats.triangles+".";
}
function play(){if(timer!==null){stop();return}if(N("step")>=result.order.length)E("step").value=0;E("play").textContent="Pause";E("play").setAttribute("aria-pressed","true");timer=setInterval(()=>{if(N("step")>=result.order.length){stop();return}E("step").value=N("step")+1;draw()},550/N("speed"));draw()}
["family","n","p"].forEach(id=>E(id).addEventListener("input",rebuild));E("seed").addEventListener("change",rebuild);
["start","mode"].forEach(id=>E(id).addEventListener("change",search));E("step").oninput=draw;E("speed").oninput=()=>{const was=timer!==null;stop();draw();if(was)play()};
E("play").onclick=play;E("next").onclick=()=>{stop();E("step").value=Math.min(result.order.length,N("step")+1);draw()};
E("reset").onclick=()=>{E("family").value="path";E("n").value=10;E("p").value=.25;E("seed").value=42;E("mode").value="bfs";E("speed").value=1;rebuild();E("start").value=0;search()};
E("toggle").onclick=()=>{let u=N("u"),v=N("v");if(u===v){E("editStatus").textContent="Self-loops are excluded in this simple graph lab.";return}if(!g.directed&&u>v)[u,v]=[v,u];const exists=g.edges.some(e=>e[0]===u&&e[1]===v);g=M.graph(g.n,exists?g.edges.filter(e=>e[0]!==u||e[1]!==v):[...g.edges,[u,v]],g.directed);E("editStatus").textContent=(exists?"Removed":"Added")+" edge "+u+" → "+v;search()};
E("theme").onclick=()=>{document.documentElement.dataset.theme=document.documentElement.dataset.theme==="light"?"dark":"light"};
E("export").onclick=()=>{const url=URL.createObjectURL(new Blob([JSON.stringify(g,null,2)],{type:"application/json"})),a=document.createElement("a");a.href=url;a.download="graph.json";a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)};
document.addEventListener("visibilitychange",()=>{if(document.hidden)stop()});rebuild();
