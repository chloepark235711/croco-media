import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
q='''query($i:PostsInput!,$a:String){ posts(input:$i, first:50, after:$a){ edges{ node{ id status dueAt sentAt text externalLink channelId metadata{ ... on YoutubePostMetadata { title } } assets{ __typename source type status } metrics{ name value } } } pageInfo{ hasNextPage endCursor } } }'''
i={"organizationId":"6b07ee3810cb145fff977b52","filter":{"channelIds":["6b07ee6b8541f09ecbac9a8f"],"dueAt":{"start":sys.argv[1],"end":sys.argv[2]}}}
a=None; out=[]
while True:
    r=gql(q,{"i":i,"a":a})
    if "errors" in r: print(json.dumps(r)[:2000]); break
    p=r["data"]["posts"]; out+= [e["node"] for e in p["edges"]]
    if not p["pageInfo"]["hasNextPage"]: break
    a=p["pageInfo"]["endCursor"]
json.dump(out,open(sys.argv[3],"w"),indent=1,ensure_ascii=False)
for n in out: print(n["id"],n["status"],n["dueAt"],(n.get("metadata") or {}).get("title"),n.get("externalLink"),[(m["name"],m["value"]) for m in (n.get("metrics") or [])][:6])
