import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
EPS=[("20261205-01","2026-12-05T12:00:00-07:00","Guess with Croco 15: Is the Sky Blue? 💙 for Toddlers | Croco's Little World #Shorts",
"What color is the sky? Blue! A blue flower, too! Find something blue with Croco!\nFor parents: go on a little \"blue hunt\" at home or outside — point and say \"blue!\" each time you find one.\n#CrocosLittleWorld #GuessWithCroco #ColorsForKids #ToddlerLearning"),
("20261205-02","2026-12-05T17:00:00-07:00","Croco & Pebble 12: Can I Play Too? 🟡 for Toddlers | Croco's Little World #Shorts",
"Pebble asks, \"Can I play too?\" Croco says, \"Yes! Let's play!\" Playing together is fun!\nFor parents: practice the words \"Can I play too?\" with your child before playdates — and cheer when they welcome a friend.\n#CrocosLittleWorld #CrocoAndPebble #SocialSkillsForKids #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-05/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
