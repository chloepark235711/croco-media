import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261229-01","2026-12-29T12:00:00-07:00","Guess with Croco 29: Long or Short? 🧣 for Toddlers | Croco's Little World #Shorts",
 "A long blue scarf and a short pink scarf! Which one is long? Guess with Croco!\n\nFor parents: lay two socks or ribbons side by side and ask, \"Which one is long? Which one is short?\"\n\n#CrocosLittleWorld #GuessWithCroco #Opposites #ToddlerLearning"),
("20261229-02","2026-12-29T17:00:00-07:00","Move with Croco 19: Hands Together! 👐 for Toddlers | Croco's Little World #Shorts",
 "Hands together, hands apart! Move your hands nice and slow with Croco.\n\nFor parents: sit face to face, open your hands wide, then bring them softly together and say the words.\n\n#CrocosLittleWorld #MoveWithCroco #CopyTheMove #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-29/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
