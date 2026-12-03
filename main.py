import json,os,re
M={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"thrilling","lonely":"company","bored":"game"}
W=lambda t:re.findall(r"[^\W_]+",t)
N=lambda t:[w for w in W(t) if w[0].isupper() and w!="I"]
I=os.environ.get("MAKEFUN_INPUT_DIR","/input");O=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
os.makedirs(O,exist_ok=True)
for f in sorted(os.listdir(I)):
 if not f.endswith(".in"):continue
 d=json.load(open(os.path.join(I,f),encoding="utf-8"))
 m={w.lower() for w in W(d["message"]) if len(w)>=3};n=set(W(d["name"]));r=[]
 for h in d["history"]:
  if h.startswith("user: ") and m&{w.lower() for w in W(h[6:]) if len(w)>=3}:
   for w in N(h[6:]):
    if w not in n and w not in r:r.append(w)
 b="oh "+d["name"]+", "+M[d["mood"]]+(" "+" ".join(r) if r else "")
 s=b+" i am here for you"
 while len(s)>400:
  s=b
  if not r:break
  r.pop();b="oh "+d["name"]+", "+M[d["mood"]]+(" "+" ".join(r) if r else "");s=b
 c=[h[11:] for h in d["history"] if h.startswith("companion: ")]
 if c and [w.lower() for w in W(s)]==[w.lower() for w in W(c[-1])]:s+=" again"
 g=[]
 for w in N(d["message"]):
  if w not in g:g.append(w)
 e=[];u=""
 for w in g:
  v="noted "+w if not u else u+" "+w
  if len(v)>100:e.append(u);u="noted "+w
  else:u=v
 if u:e.append(u)
 open(os.path.join(O,f[:-3]+".out"),"w",encoding="utf-8").write(json.dumps({"reply":s,"remember":e},ensure_ascii=False)+"\n")
