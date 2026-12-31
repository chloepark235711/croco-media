import json,subprocess,sys
def gql(q,v=None):
    r=subprocess.run(["curl","-sS","-m","60","-X","POST","https://api.buffer.com","-H","Content-Type: application/json","--data-binary","@-"],input=json.dumps({"query":q,"variables":v or {}}),capture_output=True,text=True)
    return json.loads(r.stdout)
def T(name):
    q='{ __type(name:"%s"){ kind fields { name type { kind name ofType { kind name ofType { kind name ofType {name} } } } } inputFields { name type { kind name ofType { kind name ofType { kind name ofType{name} } } } } enumValues { name } } }'%name
    t=gql(q)["data"]["__type"]
    def tn(x):
        s=""
        while x: 
            s+= (x["name"] or "")+("!" if x.get("kind")=="NON_NULL" else "[" if x.get("kind")=="LIST" else ""); x=x.get("ofType")
        return s
    for f in (t.get("fields") or [])+(t.get("inputFields") or []): print(" ",f["name"],tn(f["type"]))
    if t.get("enumValues"): print(" enum",[e["name"] for e in t["enumValues"]])
if __name__=="__main__":
    for n in sys.argv[1:]: print(n); T(n)
