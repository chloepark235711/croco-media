import subprocess,sys
EP=sys.argv[1]; OUT=sys.argv[2]; G=sys.argv[3] if len(sys.argv)>3 else "0"
import os
_B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=_B+"/tts/"
I=_B+"/clips/"
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
bell=lambda f=1046.5:f"aevalsrc='(0.22*sin(2*PI*{f}*t)+0.06*sin(2*PI*{2*f}*t))*exp(-5*t)':s=48000:d=0.7,afade=t=in:d=0.01"
tap="aevalsrc='0.35*sin(2*PI*180*t)*exp(-28*t)':s=48000:d=0.25,lowpass=f=1200"
boop="aevalsrc='0.25*sin(2*PI*(600*t+500*t*t))*exp(-9*t)':s=48000:d=0.35"
pluck=lambda f:f"aevalsrc='0.22*sin(2*PI*{f}*t)*exp(-7*t)':s=48000:d=0.6"
rustle="anoisesrc=d=0.8:c=pink:a=0.10:r=48000,highpass=f=1500,lowpass=f=6000,afade=t=in:d=0.2,afade=t=out:st=0.4:d=0.4"
baa="aevalsrc='0.20*(sin(2*PI*(300*t+2.2*sin(2*PI*7*t)))+0.5*sin(2*PI*(600*t+4.4*sin(2*PI*7*t)))+0.25*sin(2*PI*(900*t+6.6*sin(2*PI*7*t))))*(1-exp(-25*t))*exp(-3.2*t)':s=48000:d=0.6,lowpass=f=2200,afade=t=out:st=0.45:d=0.15"
wind="anoisesrc=d=3.6:c=pink:a=0.12:r=48000,bandpass=f=700:w=500,afade=t=in:d=1.2,afade=t=out:st=2.2:d=1.4"
DUR=12.0
oink="aevalsrc='0.30*(sin(2*PI*(170*t+3*sin(2*PI*30*t)))+0.6*sin(2*PI*(340*t+6*sin(2*PI*30*t)))+0.3*sin(2*PI*(510*t)))*(1-exp(-40*t))*exp(-9*t)':s=48000:d=0.28,lowpass=f=1400,afade=t=out:st=0.2:d=0.08"
hug="aevalsrc='0.18*sin(2*PI*392*t)+0.12*sin(2*PI*493.88*t)+0.10*sin(2*PI*587.33*t)':s=48000:d=1.4,afade=t=in:d=0.5,afade=t=out:st=0.6:d=0.8"
neigh="aevalsrc='0.22*(sin(2*PI*(520*t-260*t*t+18*sin(2*PI*11*t)))+0.5*sin(2*PI*(1040*t-520*t*t+36*sin(2*PI*11*t))))*(1-exp(-30*t))*exp(-2.6*t)':s=48000:d=0.75,lowpass=f=2600,afade=t=out:st=0.55:d=0.2"
clop="aevalsrc='0.4*sin(2*PI*900*t)*exp(-60*t)':s=48000:d=0.12,highpass=f=300"
SEGS=[(0,4.0),(0,4.0),(0,4.0)]
tweet="aevalsrc='0.16*sin(2*PI*(2600*t+9000*t*t))*(1-exp(-60*t))*exp(-14*t)':s=48000:d=0.18,afade=t=out:st=0.12:d=0.06"
woof="aevalsrc='0.0*t':s=48000:d=0.1"
roll="aevalsrc='0.18*sin(2*PI*(392*t+700*t*t))*(1-exp(-40*t))*exp(-4*t)':s=48000:d=0.6,afade=t=out:st=0.45:d=0.15"
whoosh="anoisesrc=d=0.9:c=pink:a=0.10:r=48000,bandpass=f=900:w=600,afade=t=in:d=0.35,afade=t=out:st=0.45:d=0.45"
sparkle="aevalsrc='0.12*sin(2*PI*1318.5*t)*exp(-6*t)+0.10*sin(2*PI*1568*t)*exp(-6*t)*gte(t,0.12)':s=48000:d=0.8,afade=t=out:st=0.5:d=0.3"
pop="aevalsrc='0.3*sin(2*PI*(400*t+900*t*t))*exp(-18*t)':s=48000:d=0.25"
tiptoe="aevalsrc='0.16*sin(2*PI*1500*t)*exp(-45*t)':s=48000:d=0.12,highpass=f=600"
stomp="aevalsrc='0.55*sin(2*PI*(110*t-60*t*t))*exp(-14*t)':s=48000:d=0.35,lowpass=f=400"
shh="anoisesrc=d=0.7:c=white:a=0.06:r=48000,highpass=f=2500,afade=t=in:d=0.15,afade=t=out:st=0.35:d=0.35"
hoo="aevalsrc='0.22*sin(2*PI*(420*t-40*t*t))*(1-exp(-20*t))*exp(-3*t)':s=48000:d=0.5,lowpass=f=900,afade=t=out:st=0.35:d=0.15"
squeak="aevalsrc='0.14*sin(2*PI*(2200*t+3000*t*t))*(1-exp(-80*t))*exp(-12*t)':s=48000:d=0.16,afade=t=out:st=0.12:d=0.04"
buzz="aevalsrc='0.10*sin(2*PI*(220*t+3*sin(2*PI*25*t)))*(0.6+0.4*sin(2*PI*6*t))':s=48000:d=0.9,lowpass=f=1800,afade=t=in:d=0.15,afade=t=out:st=0.6:d=0.3"
step="aevalsrc='0.30*sin(2*PI*(140*t-50*t*t))*exp(-22*t)':s=48000:d=0.2,lowpass=f=500"
freeze="aevalsrc='0.14*sin(2*PI*1568*t)*exp(-9*t)+0.10*sin(2*PI*2093*t)*exp(-9*t)':s=48000:d=0.5"
cluck="aevalsrc='0.28*(sin(2*PI*(330*t+4*sin(2*PI*40*t)))+0.5*sin(2*PI*(660*t)))*(1-exp(-60*t))*exp(-16*t)':s=48000:d=0.2,lowpass=f=1800,afade=t=out:st=0.15:d=0.05"
blanket="anoisesrc=d=0.6:c=pink:a=0.08:r=48000,highpass=f=800,lowpass=f=4000,afade=t=in:d=0.2,afade=t=out:st=0.3:d=0.3"
shake="anoisesrc=d=0.5:c=pink:a=0.07:r=48000,highpass=f=2500,lowpass=f=7000,volume='0.6+0.4*sin(2*PI*12*t)':eval=frame,afade=t=in:d=0.08,afade=t=out:st=0.3:d=0.2"
fluff="anoisesrc=d=0.45:c=pink:a=0.09:r=48000,highpass=f=600,lowpass=f=3000,afade=t=in:d=0.1,afade=t=out:st=0.2:d=0.25"
drip="aevalsrc='0.22*sin(2*PI*(1400*t-2500*t*t))*exp(-25*t)':s=48000:d=0.2"
grow="aevalsrc='0.14*sin(2*PI*(392*t+500*t*t))*(1-exp(-30*t))*exp(-2.5*t)':s=48000:d=0.9,afade=t=out:st=0.6:d=0.3"
munch="anoisesrc=d=0.18:c=pink:a=0.16:r=48000,highpass=f=900,lowpass=f=3500,afade=t=in:d=0.02,afade=t=out:st=0.06:d=0.12"
knock="aevalsrc='0.45*sin(2*PI*420*t)*exp(-45*t)+0.2*sin(2*PI*910*t)*exp(-60*t)':s=48000:d=0.2"
chord="aevalsrc='0.14*sin(2*PI*392*t)+0.10*sin(2*PI*523.25*t)':s=48000:d=1.2,afade=t=in:d=0.3,afade=t=out:st=0.5:d=0.7"
rain="anoisesrc=d=13:c=pink:a=0.035:r=48000,highpass=f=1200,lowpass=f=6000,afade=t=in:d=0.5,afade=t=out:st=11:d=2"
CFG={"01":dict(segs=[("s1p",0,1.8,1.0),("s1p",2.2,4.0,1.0,"crop=iw*0.84:ih*0.84:iw*0.16:ih*0.05"),("s3r",0.3,2.1,1.0,"crop=iw*0.48:ih*0.48:iw*0.52:ih*0.52"),("s2f",0,1.8,1.0),("s1p",0.6,2.4,1.0),("s3f",0,2.0,1.0),("s3f",0,2.08,1.202)],dur=13.5,y=0.06,
 caps=[(0,1.8,"Tall|or short?"),(1.8,3.6,"Wow!|So tall!"),(3.6,5.4,"Is this|one tall?"),(5.4,7.2,"No!|It's short!"),(7.2,9.0,"Blue tower|is tall!"),(9.0,11.0,"Yellow tower|is short!"),(11.0,13.5,"Your turn!|Which is tall?")],
 sfx=[(pop,1.7),(knock,3.6),(knock,3.85),(sparkle,5.4),(grow,7.0),(pop,8.95),(bell(),11.0)],vstart=[0.5,1.95,3.9,5.6,7.4,9.2,11.2]),
"02":dict(segs=[("s3",1.95,3.95,1.0,"crop=iw*0.86:ih*0.86:iw*0.07:ih*0.08"),("s3v",0.1,1.9,1.0),("s3",2.1,3.9,1.0,"crop=iw*0.93:ih*0.93:iw*0.035:ih*0.04"),("s3v",2.6,4.04,1.25),("s3h",0,1.44,1.25),("s3",0,1.5,1.2),("s3v",2.6,4.04,1.18),("s3h",0,0.7,1.25)],dur=13.5,y=0.06,
 caps=[(0,2.0,"Where are|Croco's hands?"),(2.0,3.8,"My hands|are hiding!"),(3.8,5.6,"One, two,|three!"),(5.6,7.4,"Here|they are!"),(7.4,9.2,"Hide|your hands!"),(9.2,11.0,"Hide,|hide, hide!"),(11.0,13.5,"Your turn!|Show your hands!")],
 sfx=[(pop,1.9),(tap,3.95),(tap,4.4),(tap,4.85),(sparkle,5.7),(whoosh,9.2),(bell(),11.0)],vstart=[0.5,2.15,3.95,5.8,7.6,9.4,11.2])}

DUR=CFG[EP[-2:]]["dur"]
caps=CFG[EP[-2:]]["caps"]; sfx=CFG[EP[-2:]]["sfx"]; SEGS=CFG[EP[-2:]]["segs"]
vstart=CFG[EP[-2:]]["vstart"]
def esc(s): return s.replace("'", "’").replace(":", "\\:").replace(",", "\\,")
N="scale=1080:1920:flags=lanczos,setsar=1,fps=30"
fc=[]; pad=DUR-sum((x[5] if len(x)>5 else (x[2]-x[1])*x[3]) for x in SEGS); n=len(SEGS)
for i,x in enumerate(SEGS):
    f,a,b,k=x[:4]; cr=(x[4]+",") if len(x)>4 and x[4] else ""
    hold=x[5] if len(x)>5 else 0
    pp=f",tpad=stop_mode=clone:stop_duration={pad+0.1:.2f}" if i==n-1 else ""
    if hold: fc.append(f"[{i}:v]{cr}trim={a}:{b},setpts=PTS-STARTPTS,{N},trim=end_frame=1,tpad=stop_mode=clone:stop_duration={hold},setpts=PTS-STARTPTS[v{i}]")
    else: fc.append(f"[{i}:v]{cr}trim={a}:{b},setpts={k}*(PTS-STARTPTS){pp},{N}[v{i}]")
fc.append("".join(f"[v{i}]" for i in range(n))+f"concat=n={n}:v=1:a=0,trim=0:{DUR},setpts=PTS-STARTPTS[vc]")
dt=[]
for a,b,t,*yy in caps:
    ls=t.split("|")
    for k,l in enumerate(ls):
        y=f"h*{yy[0] if yy else CFG[EP[-2:]].get('y',0.72)}+{(k-(len(ls)-1)/2)*120:.0f}"
        dt.append(f"drawtext=fontfile={FONT}:text='{esc(l)}':fontcolor=white:fontsize={min(110,int(940/(len(l)*0.62)))}:borderw=9:bordercolor=0x222222:x=(w-text_w)/2:y={y}:enable='between(t,{a},{b-0.001})'")
fc.append("[vc]"+",".join(dt)+"[vout]")
chime="aevalsrc='0.5*sin(2*PI*523.25*t)*lt(t,0.13)+0.5*sin(2*PI*659.25*t)*gte(t,0.13)*lt(t,0.26)+0.5*sin(2*PI*783.99*t)*gte(t,0.26)':s=48000:d=0.5,afade=t=in:d=0.02,afade=t=out:st=0.3:d=0.2"
fc.append(chime+f",apad=whole_dur={DUR}[c]"); lab=["[c]"]
for i,(src,t) in enumerate(sfx):
    fc.append(src+f",volume=0.6,adelay={int(t*1000)}:all=1,apad=whole_dur={DUR}[s{i}]"); lab.append(f"[s{i}]")
fc.append(f"anoisesrc=d={DUR}:c=brown:a=0.03:r=48000,lowpass=f=600,afade=t=in:d=1,afade=t=out:st={DUR-1.5}:d=1.5[bed]"); lab.append("[bed]")
e=EP[-2:]
for i,t in enumerate(vstart):
    vol=2.53 if i in CFG[EP[-2:]].get("animal",[]) else 2.2
    fc.append(f"[{len(SEGS)+i}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},adelay={int(t*1000)}:all=1,apad=whole_dur={DUR}[t{i}]"); lab.append(f"[t{i}]")
fc.append(f"{''.join(lab)}amix=inputs={len(lab)}:normalize=0,atrim=0:{DUR},volume={G}dB,alimiter=limit=0.85:level=false[aout]")
ins=sum([["-i",I.rsplit("/",1)[0]+f"/{EP}-{x[0]}.mp4"] for x in SEGS],[])+sum([["-i",S+f"{EP}-{i}.mp3"] for i in range(len(vstart))],[])
cmd=["ffmpeg","-v","error","-y"]+ins+["-filter_complex",";".join(fc),"-map","[vout]","-map","[aout]","-c:v","libx264","-preset","slow","-crf","18","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-ar","48000","-ac","2","-t",str(DUR),"-movflags","+faststart",OUT]
subprocess.run(cmd,check=True); print(OUT)
