import json,hashlib,shutil,os
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R="/home/user/inbox-wt"
sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
ids={}
for l in open(W+"/rids.txt"):
    e,t,r,s=l.strip().split(","); ids[(e,t)]=(r,s)
Q={"20270102-01":[("s1","PASS 2.92-4.04 forward+reverse (open mouth 0.5-2.0 s and blink 2.6 s left out)"),("s2","PASS 3.3-3.85 forward+reverse (open mouth 0.9-1.2 and 2.1-3.0 s left out); very small bump on top of the head"),("s3","PASS 0.3-3.0; tail wags behind the body")],
"20270102-02":[("s2","PASS all, forward+reverse; only scene used in the final")]}
FAIL={"20270102-01":[],"20270102-02":[("s1","not used: hands rest on the toes, not the knees; green crest on the head"),("s3","not used: hands on the toes, not on the tummy")]}
led=open(R+"/ledger/ledger.csv","a")
for e,sc in Q.items():
    d=f"{R}/clips/2027-01-02/{e}"; os.makedirs(d,exist_ok=True); S=[]
    for n,(t,q) in enumerate(sc,1):
        f=f"scene-{n:02d}.mp4"; shutil.copy(f"{W}/clips/{e}-{t}.mp4",f"{d}/{f}")
        S.append(dict(file=f,sha256=sha(f"{d}/{f}"),request_id=ids[(e,t)][0],model="kling-video/v4.0/reference-to-video",seconds=4,resolution="720p",aspect_ratio="9:16",price=0.5028,test=False,qa=q))
    fn=f"final-{e}.mp4"; shutil.copy(f"{W}/{fn}",f"{d}/{fn}")
    json.dump(dict(episode=e,publish_date="2027-01-02",reference="reference/croco-face.png sha256 fc7d52460e1c992f0083a8477c82287732f4c34b359ea3f5590ae2587b290141",scenes=S,failed_requests=[dict(scene=int(t[1]),take=("retry" if t[-1]=="r" else "first"),request_id=ids[(e,t)][0],price=0.5028,reason=w) for t,w in FAIL[e]],final=dict(file=fn,sha256=sha(f"{d}/{fn}"),duration=13.5,size="1080x1920",audio="chime+sfx+ElevenLabs voices per character")),open(d+"/manifest.json","w"),indent=1)
    for t in sorted(k[1] for k in ids if k[0]==e):
        r,s=ids[(e,t)]; led.write(f"2027-01-01,{e},{t[1]}{'-retry' if t[-1]=='r' else ''},kling-video/v4.0/reference-to-video,4,720p,{r},{s},0.5028\n")
