import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261222-01","2026-12-22T12:00:00-07:00","Move with Croco 15: Pat Your Feet! 🦶 for Toddlers | Croco's Little World #Shorts",
 "Where are your feet? Pat, pat, pat with Croco! Now stop — hands still!\n\nFor parents: sit on the floor together, pat your feet slowly and say \"stop!\" — it teaches a body part and listening.\n\n#CrocosLittleWorld #MoveWithCroco #BodyParts #ToddlerLearning"),
("20261222-02","2026-12-22T17:00:00-07:00","Croco & Pebble 18: Feed the Bunny! 🐰 for Toddlers | Croco's Little World #Shorts",
 "The little bunny is hungry! Croco and Pebble share a carrot — slowly, slowly. Munch, munch, munch!\n\nFor parents: play \"feed the bunny\" with a soft toy. Say \"slowly\" and \"here you go\" to practice gentle hands with animals.\n\n#CrocosLittleWorld #CrocoAndPebble #BeKind #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-22/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
