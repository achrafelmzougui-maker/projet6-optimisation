"""Reconstruit la démonstration statique à partir de l'analyse Python."""
import os, runpy, json
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
os.environ["MPLBACKEND"]="Agg"
g=runpy.run_path("analyse.py")
t=g["arbre"].tree_
rows=[]
for i in sorted(g["test"]):
    rows.append([int(i),int(g["y"].loc[i]),g["X"].loc[i].tolist()])
p=dict(rows=rows,mu=g["mu"].tolist(),sd=g["sigma"].tolist(),w=g["w"].tolist(),b=float(g["b"]),
       tree=[[int(t.feature[j]),float(t.threshold[j]),int(t.children_left[j]),int(t.children_right[j]),float(t.value[j,0,1]/t.value[j,0].sum())] for j in range(t.node_count)],
       costs=[round(float(x),9) for x in g["couts"]],low=g["X"].min().tolist(),high=g["X"].max().tolist(),
       stats={k:float(g[k]) for k in ["d","s","Z","p","probabilite","bas","haut","se","alpha"]})
html=Path("interface.html.in").read_text(encoding="utf-8")
assert html.count("__MODEL__")==1
Path("index.html").write_text(html.replace("__MODEL__",json.dumps(p,separators=(',',':'),allow_nan=False)),encoding="utf-8")
