import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
EPS=[("20261203-01","2026-12-03T12:00:00-07:00","Guess with Croco 13: Where Is the Ball? 📦 for Toddlers | Croco's Little World #Shorts",
"Where is the ball? In the box! Out of the box! Guess with Croco!\nFor parents: play \"in and out\" with a toy and a box — say \"in\" and \"out\" each time your child moves it.\n#CrocosLittleWorld #GuessWithCroco #ToddlerLearning #PreschoolWords"),
("20261203-02","2026-12-03T17:00:00-07:00","Croco & Pebble 11: Let's Take a Breath 💜 for Toddlers | Croco's Little World #Shorts",
"Feeling wiggly? Croco and Pebble breathe in... and out. Ahh, calm!\nFor parents: when big feelings come, sit together and take three slow breaths — in through the nose, out nice and slow.\n#CrocosLittleWorld #CrocoAndPebble #CalmDownForKids #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-03/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
