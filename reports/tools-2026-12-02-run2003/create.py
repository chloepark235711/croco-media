import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
EPS=[("20261202-01","2026-12-02T12:00:00-07:00","Move with Croco 8: Nod Yes, Shake No! 🍎 for Toddlers | Croco's Little World #Shorts",
"Do you like apples? Nod yes! Is the apple blue? Shake no! Move with Croco!\nFor parents: ask silly yes-or-no questions and let your child answer with a nod or a head shake.\n#CrocosLittleWorld #MoveWithCroco #ToddlerMoves #ToddlerLearning"),
("20261202-02","2026-12-02T17:00:00-07:00","Croco & Pebble 10: Gentle, Gentle! 🌸 for Toddlers | Croco's Little World #Shorts",
"Look! A little flower! Croco and Pebble touch it softly. Gentle, gentle!\nFor parents: practice \"gentle hands\" with a flower, a pet or a baby doll — slow, soft touches together.\n#CrocosLittleWorld #CrocoAndPebble #KindnessForKids #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-02/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
