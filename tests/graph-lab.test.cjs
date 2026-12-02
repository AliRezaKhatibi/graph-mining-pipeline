const test=require("node:test");
const assert=require("node:assert/strict");
const M=require("../docs/graph-math.js");
test("graph families and exact counts",()=>{
  assert.equal(M.family("complete",6).edges.length,15);
  assert.equal(M.family("tree",8).edges.length,7);
  assert.equal(M.family("bipartite",6).edges.length,9);
  assert.equal(M.metrics(M.family("complete",5)).triangles,10);
});
test("BFS shortest distances and disconnected vertices",()=>{
  const g=M.graph(5,[[0,1],[1,2],[0,3]]);
  assert.deepEqual(M.traverse(g,0).distance,[0,1,2,1,-1]);
  assert.equal(M.metrics(g).components,2);
});
test("directed reachability and symmetry",()=>{
  const g=M.graph(3,[[0,1],[1,2]],true);
  assert.deepEqual(M.traverse(g,2).order,[2]);
  assert.equal(M.metrics(g).components,1);
  assert.equal(M.adjacency(g)[1][0],0);
  assert.deepEqual(M.adjacency(M.graph(2,[[0,1]])),[[0,1],[1,0]]);
});
test("seed reproducibility and DFS coverage",()=>{
  const g=M.family("random",20,42,.3);
  assert.deepEqual(g,M.family("random",20,42,.3));
  assert.deepEqual(M.traverse(g,0,"dfs").order.sort(),M.traverse(g,0).order.sort());
  assert.throws(()=>M.graph(2,[[0,0]]));
});
