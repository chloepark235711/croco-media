import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
EPS=[("20261213-01","2026-12-13T12:00:00-07:00","Move with Croco 12: Pat, Pat, Tummy! 🥁 for Toddlers | Croco's Little World #Shorts",
"Where is your tummy? Pat, pat, pat! Pat your tummy with Croco!\nFor parents: ask \"Where is your tummy?\" and pat gently together — a calm, playful way to learn body words.\n#CrocosLittleWorld #MoveWithCroco #BodyParts #ToddlerLearning"),
("20261213-02","2026-12-13T17:00:00-07:00","Croco & Pebble 14: You First! 🌸 for Toddlers | Croco's Little World #Shorts",
"Croco says \"You first!\" and Pebble goes through the flower arch. So kind! Say \"You first!\" with Croco!\nFor parents: practice \"You first!\" at the door at home — praise your child for letting someone go first.\n#CrocosLittleWorld #CrocoAndPebble #Kindness #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-13/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
