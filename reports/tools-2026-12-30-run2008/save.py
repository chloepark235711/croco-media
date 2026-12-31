import json,hashlib,shutil,os
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); R="/home/user/croco-media"
sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
ids={}
for l in open(W+"/rids.txt"):
    e,t,r,s=l.strip().split(","); ids[(e,t)]=(r,s)
Q={"20261231-01":[("s1","PASS 0-2.2 (slightly open mouth after 2.25 s)"),("s2","PASS 0-1.9; tiny green head bump removed in edit (tools/fix.py); reads as one block + small top"),("s3r","retry; PASS 3.12-4.05 forward+reverse, generated yellow head horn removed in edit (tools/fix.py); 0.3-2.1 only as a crop of the yellow blocks")],
"20261231-02":[("s1","FAIL pointed teeth - not used in final"),("s2r","retry; FAIL tapered teeth in close-up - not used in final"),("s3","PASS all; the whole final is cut from this scene (crops, reverse, forward+reverse)")]}
FAIL={"20261231-01":[("s2r","stack cropped at the frame edge, open mouth - not used"),("s3","yellow tower came out 3 blocks high, not short")],"20261231-02":[("s2","tapered teeth, half-closed eyes")]}
led=open(R+"/ledger/ledger.csv","a")
for e,sc in Q.items():
    d=f"{R}/clips/2026-12-31/{e}"; os.makedirs(d,exist_ok=True); S=[]
    for n,(t,q) in enumerate(sc,1):
        f=f"scene-{n:02d}.mp4"; shutil.copy(f"{W}/clips/{e}-{t}.mp4",f"{d}/{f}")
        S.append(dict(file=f,sha256=sha(f"{d}/{f}"),request_id=ids[(e,t)][0],model="kling-video/v4.0/reference-to-video",seconds=4,resolution="720p",aspect_ratio="9:16",price=0.5028,test=False,qa=q))
    fn=f"final-{e}.mp4"; shutil.copy(f"{W}/{fn}",f"{d}/{fn}")
    json.dump(dict(episode=e,publish_date="2026-12-31",reference="reference/croco-face.png sha256 fc7d52460e1c992f0083a8477c82287732f4c34b359ea3f5590ae2587b290141",scenes=S,failed_requests=[dict(scene=int(t[1]),take=("retry" if t[-1]=="r" else "first"),request_id=ids[(e,t)][0],price=0.5028,reason=w) for t,w in FAIL[e]],final=dict(file=fn,sha256=sha(f"{d}/{fn}"),duration=13.5,size="1080x1920",audio="chime+sfx+ElevenLabs voices per character")),open(d+"/manifest.json","w"),indent=1)
    for t in sorted(k[1] for k in ids if k[0]==e):
        r,s=ids[(e,t)]; led.write(f"2026-12-30,{e},{t[1]}{'-retry' if t[-1]=='r' else ''},kling-video/v4.0/reference-to-video,4,720p,{r},{s},0.5028\n")
