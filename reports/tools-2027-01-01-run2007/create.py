import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20270102-01","2027-01-02T12:00:00-07:00","Guess with Croco 33: Which One Is Missing? 🟡 for Toddlers | Croco's Little World #Shorts",
 "Three blocks! Uh-oh, one is missing. Look and guess with Croco!\n\nFor parents: put out three toys, hide one, and ask, \"Which one is missing?\" (At the end, the blue block is missing.)\n\n#CrocosLittleWorld #GuessWithCroco #MemoryGame #ToddlerLearning"),
("20270102-02","2027-01-02T17:00:00-07:00","Move with Croco 21: Slide Your Hands! 🙌 for Toddlers | Croco's Little World #Shorts",
 "Slide your hands from your tummy to your toes! Move slowly with Croco!\n\nFor parents: sit together and slide your hands down and back up, nice and slow.\n\n#CrocosLittleWorld #MoveWithCroco #CopyTheMove #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2027-01-02/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
