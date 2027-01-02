# fix.py: remove a small generated head horn/bump (row-wise background fill) and build reversed / palindrome clips
import subprocess,os,numpy as np
from PIL import Image
C=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/clips/20270102-"
W,H=720,1280
def rd(n,a=0,b=99):
    r=subprocess.run(["ffmpeg","-v","error","-i",C+n+".mp4","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    f=np.frombuffer(r,np.uint8).reshape(-1,H,W,3).copy(); return f[round(a*24):round(b*24)]
def wr(n,f):
    subprocess.run(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","24","-i","-","-c:v","libx264","-crf","10","-pix_fmt","yuv420p",C+n+".mp4"],input=np.ascontiguousarray(f).tobytes(),check=True); print(n,len(f)/24)
def dil(m,k):
    o=m.copy()
    for dy in range(-k,k+1):
        for dx in range(-k,k+1): o|=np.roll(np.roll(m,dy,0),dx,1)
    return o
def fill(f,box,key,k=4):
    x0,y0,x1,y1=box
    for im in f:
        r=im[y0:y1,x0:x1].astype(np.float32); m=dil(key(r),k); m[:, :3]=m[:,-3:]=False
        for y in range(r.shape[0]):
            xs=np.where(m[y])[0]
            if len(xs)==0: continue
            a,b=xs[0]-1,xs[-1]+1; A=r[y,max(0,a-3):a+1].mean(0); B=r[y,b:b+4].mean(0)
            t=np.linspace(0,1,b-a+1)[:,None]; r[y,a:b+1]=A*(1-t)+B*t
        im[y0:y1,x0:x1]=r.clip(0,255).astype(np.uint8)
    return f
if __name__=="__main__":
    a=rd("01-s1",0,2.2); wr("01-s1p",np.concatenate([a,a[-2:0:-1]]))
    s=rd("01-s3r",3.12,4.05)
    s=fill(s,(300,270,460,400),lambda r:(r[...,0]-r[...,2]>55)&(r[...,0]>r[...,1]+3),9); wr("01-s3f",np.concatenate([s,s[-2:0:-1],s,s[-2:0:-1]]))
    b=rd("01-s2",0,1.9)
    b=fill(b,(310,130,400,171),lambda r:(r[...,1]>r[...,0]+6)); wr("01-s2f",b)
    v=rd("02-s3"); wr("02-s3v",v[::-1])
    h=rd("02-s3",0,0.42); h=np.concatenate([h,h[-2:0:-1]]); wr("02-s3h",np.concatenate([h]*3))
