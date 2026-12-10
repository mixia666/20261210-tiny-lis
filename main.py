import os
from bisect import bisect_left as B
# LIS length per case, patience sorting: keep the smallest possible tail
# of an increasing subsequence of each length; each number replaces the
# first tail >= it (bisect_left, so equal values never both count).
# Reads /input/<id>.in (or MAKEFUN_INPUT_DIR), writes /output/<id>.out.
i=os.environ.get("MAKEFUN_INPUT_DIR","/input");o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
f=[n for n in os.listdir(i)if n.endswith(".in")][0]
d=open(i+"/"+f).read().split();t=int(d[0]);k=1;r=[]
for _ in range(t):
 n=int(d[k]);k+=1;a=[]
 for x in map(int,d[k:k+n]):a[B(a,x):B(a,x)+1]=[x]
 k+=n;r.append(str(len(a)))
os.makedirs(o,exist_ok=True)
open(o+"/"+f[:-3]+".out","w").write("\n".join(r)+"\n")
