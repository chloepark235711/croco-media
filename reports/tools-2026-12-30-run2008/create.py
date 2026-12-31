import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261231-01","2026-12-31T12:00:00-07:00","Guess with Croco 31: Tall or Short? 🟦 for Toddlers | Croco's Little World #Shorts",
 "One tower is tall and one tower is short! Can you tell which is which? Guess with Croco!\n\nFor parents: build one tall tower and one short tower with blocks, then ask, \"Which one is tall? Which one is short?\"\n\n#CrocosLittleWorld #GuessWithCroco #Opposites #ToddlerLearning"),
("20261231-02","2026-12-31T17:00:00-07:00","Move with Croco 20: Hide Your Hands! 🙌 for Toddlers | Croco's Little World #Shorts",
 "Where did Croco's hands go? Hide your hands, then show your hands! Move with Croco!\n\nFor parents: sit face to face, hide your hands behind your back, count to three, and show them together.\n\n#CrocosLittleWorld #MoveWithCroco #CopyTheMove #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-31/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
