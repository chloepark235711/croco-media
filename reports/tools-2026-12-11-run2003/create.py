import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
EPS=[("20261212-01","2026-12-12T12:00:00-07:00","Guess with Croco 17: Who Says Ribbit? 🐸 for Toddlers | Croco's Little World #Shorts",
"Listen! Who says ribbit? It's a little green frog! Say ribbit with Croco!\nFor parents: say \"ribbit\" softly together, then ask \"Who says ribbit?\" — let your child point to the frog and answer.\n#CrocosLittleWorld #GuessWithCroco #AnimalSounds #ToddlerLearning"),
("20261212-02","2026-12-12T17:00:00-07:00","Move with Croco 11: Sway Like the Wind! 🍃 for Toddlers | Croco's Little World #Shorts",
"Whoosh! Sway left, sway right, slow like the wind — then stop! Sway with Croco!\nFor parents: stand up together and sway slowly side to side, then say \"Stop!\" and freeze — great for calm body control.\n#CrocosLittleWorld #MoveWithCroco #ToddlerMovement #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-12/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
