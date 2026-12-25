import json,subprocess,sys
S=sys.argv[1]
V={"narrator":"cgSgspJ2msm6clMCkdW9","croco":"bIHbv24MWmeRgasZH58o","pebble":"EXAVITQu4vr4xnSDxMaL","animal:dog":"TX3LPaxmHKxFdv7VOQHJ","animal:owl":"XrExE9yKIg1WjnnlVkGX","animal:frog":"IKne3meq5aSn9XLyUdCD","animal:mouse":"hpp4J3VqNfWAUOO0d1Us","animal:bee":"Xb7hH8MSUJpSbSDYk0k2","animal:hen":"pFZP5JQG7iQjIQuC4Bku","animal:donkey":"N2lVS1w4EtoT3dr4eOWO","animal:turkey":"iP95p4xoKVk53GoZ742B","animal:cow":"SAz9YHcvj6GT2YYXdXww"}
L=json.load(open(S+"/tools/lines.json")); tot=0
only=sys.argv[2:] 
for ep,ls in L.items():
  for i,(t,sp,tx) in enumerate(ls):
    if only and f"{ep}-{i}" not in only: continue
    body={"text":tx,"model_id":"eleven_multilingual_v2","voice_settings":({"stability":0.2,"similarity_boost":0.75,"style":0.8,"use_speaker_boost":True} if sp.startswith("animal:") else {"stability":0.35,"similarity_boost":0.8,"style":0.5,"use_speaker_boost":True})}
    out=f"{S}/tts/{ep}-{i}.mp3"; open(S+"/tts/b.json","w").write(json.dumps(body))
    r=subprocess.run(["curl","-sS","-m","60","-X","POST",f"https://api.elevenlabs.io/v1/text-to-speech/{V[sp]}?output_format=mp3_44100_128","-H","Content-Type: application/json","--data","@"+S+"/tts/b.json","-o",out,"-w","%{http_code}"],capture_output=True,text=True)
    FX={"croco":"asetrate=44100*1.20,aresample=44100,atempo=1/1.20,rubberband=pitch=1.55:formant=preserved:pitchq=quality:window=long:transients=smooth,highpass=f=120","pebble":"rubberband=pitch=1.33:formant=preserved:pitchq=quality:window=long:transients=smooth,atempo=0.95","animal:cow":"rubberband=pitch=1.22:formant=preserved:pitchq=quality:window=long:transients=smooth"}  # owner 2026-11-30: cute, non-overlapping
    if sp in FX:
      subprocess.run(["ffmpeg","-v","error","-y","-i",out,"-af",FX[sp],"-b:a","128k",out+".fx.mp3"],check=True); subprocess.run(["mv",out+".fx.mp3",out],check=True)
    d=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",out],capture_output=True,text=True).stdout.strip()
    tot+=len(tx); print(ep,i,sp,r.stdout,d,tx)
print("chars",tot)
