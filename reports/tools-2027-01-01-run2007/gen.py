import json,subprocess,sys,time,os
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def sh(args): return subprocess.run(args,capture_output=True,text=True)
def submit(ep,n):
    ref=open(S+"/refs").read().split()
    body=sh(["python3",S+"/tools/ep.py",ep,str(n)]+ref).stdout
    open(f"{S}/body-{ep}-{n}.json","w").write(body)
    r=sh(["curl","-sS","-m","90","-X","POST","https://api.higgsfield.ai/kling-video/v4.0/reference-to-video","-H","Content-Type: application/json","--data","@"+f"{S}/body-{ep}-{n}.json","-w","\n%{http_code}"])
    print(ep,n,r.stdout[-400:],r.stderr[-300:],flush=True)
    rid=json.loads(r.stdout.rsplit("\n",1)[0]).get("request_id")
    open(S+"/submitted.txt","a").write(f"{ep},{n},{rid}\n")  # save at once: 2026-12-22 lost 2 paid ids to a shell timeout
    return rid
def poll(rid):
    while True:
        r=sh(["curl","-sS","-m","60","https://api.higgsfield.ai/requests/%s/status"%rid])
        try: d=json.loads(r.stdout)
        except Exception: print("bad",r.stdout[:200],r.stderr[:200]); time.sleep(15); continue
        if d.get("status") not in ("queued","in_progress","IN_PROGRESS","QUEUED"): return d
        time.sleep(15)
if __name__=="__main__":
    jobs=[a.split(":") for a in sys.argv[1:]]  # ep:n:tag
    rids=[(ep,n,tag,submit(ep,n)) for ep,n,tag in jobs]
    for ep,n,tag,rid in rids:
        if not rid: continue
        d=poll(rid); print("DONE",ep,n,tag,rid,json.dumps(d)[:600],flush=True)
        url=(d.get("video") or {}).get("url")
        if url:
            out=f"{S}/clips/{ep}-{tag}.mp4"; os.makedirs(S+"/clips",exist_ok=True)
            print(sh(["curl","-sS","-m","300","-o",out,url,"-w","%{http_code}"]).stdout, out)
        open(S+"/rids.txt","a").write(f"{ep},{tag},{rid},{d.get('status')}\n")
