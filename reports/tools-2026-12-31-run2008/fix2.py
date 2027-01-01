# fix2.py: remove the small generated head crest in 02-s3 (fill each column above the head line with the curtain colour just above the crest)
from fix import *
def crest(f,bulge=3.0,lo=170,hi=235,y0=368,y1=420):
    for im in f:
        r=im[y0:y1].astype(np.float32); g=(r[...,1]>r[...,0]+4)
        top=np.array([np.argmax(g[:,x]) if g[:,x].any() else 99 for x in range(300)])
        px=lo+int(np.median(np.where(top[lo:hi]==top[lo:hi].min())[0])); pk=top[px]
        a,b=px-42,px+44
        ya,yb=np.median(top[a-2:a+3]),np.median(top[b-2:b+3])
        for x in range(a,b+1):
            u=(x-a)/(b-a); line=ya*(1-u)+yb*u-1.7-4*bulge*u*(1-u)
            bg=r[max(0,pk-10):pk-3,x].mean(0); e=r[int(round(line))+3,x].copy()
            for y in range(max(0,pk-3),int(line)+3):
                w=min(1,max(0,line-y+0.5)); r[y,x]=bg*w+e*(1-w)
        im[y0:y1]=r.clip(0,255).astype(np.uint8)
    return f
if __name__=="__main__":
    s=rd("02-s3",0,2.8); wr("02-s3f",crest(s))
