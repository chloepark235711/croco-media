import sys; sys.argv,a=[sys.argv[0]],sys.argv[1:]
from gen import *
import signal; signal.alarm(100)
d=poll(a[0]); print(d.get("status"), {k:v for k,v in d.items() if k not in("video","status_url","cancel_url")})
u=(d.get("video") or {}).get("url")
if u: print(sh(["curl","-sS","-m","60","-o",f"{S}/clips/{a[1]}.mp4",u,"-w","%{http_code}"]).stdout); open(S+"/rids.txt","a").write(f"{a[1]},{a[0]},{d['status']}\n")
