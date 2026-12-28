import json,hashlib,shutil,os
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R="/home/user/inbox"
sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
ids={}
for l in open(W+"/rids.txt"):
    e,t,r,s=l.strip().split(","); ids[(e,t)]=(r,s)
Q={"20261228-01":[("s1","PASS 0-3.6"),("s2","PASS 0-2.9 x1.31 (first take; retry teeth not better; mouth opens after 3 s, cut)"),("s3r","PASS 2.4-4.0 forward+reverse x1.75 (retry)")],
"20261228-02":[("s1","PASS 0-3.04 x1.25 (mouth opens at the end, cut)"),("s2","PASS after re-cut only: 1.6-2.6, right 8% cropped so 3 shell spots are visible (uncropped take FAIL: 4 spots)"),("s3","PASS 0-3.8")]}
FAIL={"20261228-01":[("s3","zoom cut, cropped pumpkin, tapered teeth"),("s2r","not used: teeth not rounder than first take")],"20261228-02":[("s2r","spots on Pebble's belly, Croco mouth opens wide, red book")]}
led=open(R+"/ledger/ledger.csv","a")
for e,sc in Q.items():
    d=f"{R}/clips/2026-12-28/{e}"; os.makedirs(d,exist_ok=True); S=[]
    for n,(t,q) in enumerate(sc,1):
        f=f"scene-{n:02d}.mp4"; shutil.copy(f"{W}/clips/{e}-{t}.mp4",f"{d}/{f}")
        S.append(dict(file=f,sha256=sha(f"{d}/{f}"),request_id=ids[(e,t)][0],model="kling-video/v4.0/reference-to-video",seconds=4,resolution="720p",aspect_ratio="9:16",price=0.5028,test=False,qa=q))
    fn=f"final-{e}.mp4"; shutil.copy(f"{W}/{fn}",f"{d}/{fn}")
    json.dump(dict(episode=e,publish_date="2026-12-28",reference="reference/croco-face.png sha256 fc7d52460e1c992f0083a8477c82287732f4c34b359ea3f5590ae2587b290141",scenes=S,failed_requests=[dict(scene=int(t[1]),request_id=ids[(e,t)][0],price=0.5028,reason=w) for t,w in FAIL[e]],final=dict(file=fn,sha256=sha(f"{d}/{fn}"),duration=13.0,size="1080x1920",audio="chime+sfx+ElevenLabs voices per character")),open(d+"/manifest.json","w"),indent=1)
    for t in sorted(k[1] for k in ids if k[0]==e):
        r,s=ids[(e,t)]; led.write(f"2026-12-27,{e},{t[1]}{'-retry' if t[-1]=='r' else ''},kling-video/v4.0/reference-to-video,4,720p,{r},{s},0.5028\n")
