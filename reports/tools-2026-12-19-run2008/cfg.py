cluck="aevalsrc='0.28*(sin(2*PI*(330*t+4*sin(2*PI*40*t)))+0.5*sin(2*PI*(660*t)))*(1-exp(-60*t))*exp(-16*t)':s=48000:d=0.2,lowpass=f=1800,afade=t=out:st=0.15:d=0.05"
blanket="anoisesrc=d=0.6:c=pink:a=0.08:r=48000,highpass=f=800,lowpass=f=4000,afade=t=in:d=0.2,afade=t=out:st=0.3:d=0.3"
CFG={"01":dict(segs=[("01-s1",0.4,1.9,1.0),("01-s1",2.3,4.0,1.0),("01-s2",1.0,4.0,1.1),("01-s3",0,4.0,1.2)],dur=12.4,
 caps=[(0,1.8,"Listen! Who is that?"),(1.8,3.4,"I hear a sound!"),(3.4,5.0,"Cluck! Cluck!"),(5.0,6.6,"It's a hen!"),(6.6,8.4,"Hello, little hen!"),(8.4,10.0,"Cluck, cluck, cluck!"),(10.0,12.4,"Your turn!|Say cluck!")],
 sfx=[(rustle,0.55),(cluck,3.2),(cluck,3.45),(sparkle,4.9),(pop,6.5),(cluck,8.2),(cluck,8.45),(bell(),10.0)],vstart=[0.5,2.0,3.5,5.1,6.7,8.45,10.15],animal=[2,5]),
"02":dict(segs=[("02-s1",0.85,4.0,1.0),("02-s2",0.8,4.0,1.2),("02-s3",0,4.0,1.25)],dur=13.0,
 caps=[(0,1.8,"Shh! Teddy is sleeping."),(1.8,3.4,"Let's whisper,|Pebble."),(3.4,5.2,"Okay. Shh, shh."),(5.2,7.4,"Quiet voices,|quiet voices."),(7.4,9.0,"Sleep well, Teddy."),(9.0,11.0,"Soft and quiet.|Good job!"),(11.0,13.0,"Your turn!|Whisper shh!")],
 sfx=[(shh,0.6),(sparkle,5.2),(blanket,7.3),(bell(),11.0)],vstart=[0.5,1.9,3.5,5.3,7.5,9.1,11.1])}
