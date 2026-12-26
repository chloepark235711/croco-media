import json,hashlib,shutil,os
W=os.path.dirname(os.path.abspath(__file__)); R="/home/user/croco-media"
sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
ids={}
for l in open(W+"/rids.txt"):
    e,t,r,s=l.strip().split(","); ids[(e,t)]=(r,s)
Q={"20261226-01":[("s1","PASS 0.42-3.9 x1.437"),("s2","PASS 0-2.6 x1.46 (later: open mouth, extra teeth, cut)"),("s3r","PASS 0.45-3.95 x1.2 (retry; first take FAIL: tapered teeth, flying balls)")],
"20261226-02":[("s1","PASS 0.95-3.95 x1.2"),("s2","PASS 2.4-4.0 x2.25"),("s3r","PASS 0-4.0 x1.45 (retry; first take FAIL: Croco face cropped at frame edge)")]}
led=open(R+"/ledger/ledger.csv","a")
for e,sc in Q.items():
    d=f"{R}/clips/2026-12-26/{e}"; os.makedirs(d,exist_ok=True); S=[]
    for n,(t,q) in enumerate(sc,1):
        f=f"scene-{n:02d}.mp4"; shutil.copy(f"{W}/clips/{e}-{t}.mp4",f"{d}/{f}")
        S.append(dict(file=f,sha256=sha(f"{d}/{f}"),request_id=ids[(e,t)][0],model="kling-video/v4.0/reference-to-video",seconds=4,resolution="720p",aspect_ratio="9:16",price=0.5028,test=False,qa=q))
    fn=f"final-{e}.mp4"; shutil.copy(f"{W}/{fn}",f"{d}/{fn}")
    json.dump(dict(episode=e,publish_date="2026-12-26",reference="reference/croco-face.png sha256 fc7d52460e1c992f0083a8477c82287732f4c34b359ea3f5590ae2587b290141",scenes=S,failed_requests=[dict(scene=3,request_id=ids[(e,"s3")][0],price=0.5028)],final=dict(file=fn,sha256=sha(f"{d}/{fn}"),duration=13.0,size="1080x1920",audio="chime+sfx+ElevenLabs voices per character")),open(d+"/manifest.json","w"),indent=1)
    for t in ("s1","s2","s3","s3r"):
        r,s=ids[(e,t)]; led.write(f"2026-12-25,{e},{t[1]}{'-retry' if t[-1]=='r' else ''},kling-video/v4.0/reference-to-video,4,720p,{r},{s},0.5028\n")
