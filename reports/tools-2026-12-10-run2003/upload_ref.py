# official Higgsfield flow: POST /files/generate-upload-url -> PUT upload_url WITH upload_headers (Content-Type + x-amz-tagging) -> public_url
import json,subprocess,sys
S=sys.argv[1]
r=subprocess.run(["curl","-sS","-m","60","-X","POST","https://api.higgsfield.ai/files/generate-upload-url","-H","Content-Type: application/json","--data",'{"content_type":"image/png"}'],capture_output=True,text=True)
d=json.loads(r.stdout)
h=sum([["-H",f"{k}: {v}"] for k,v in d['upload_headers'].items()],[])
p=subprocess.run(["curl","-sS","-m","60","-X","PUT"]+h+["--upload-file",sys.argv[2],d['upload_url'],"-o","/dev/null","-w","%{http_code}"],capture_output=True,text=True)
print("PUT",p.stdout); open(S+"/refs","w").write(d["public_url"])
