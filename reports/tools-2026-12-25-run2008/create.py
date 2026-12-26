import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261226-01","2026-12-26T12:00:00-07:00","Guess with Croco 25: Who Says Moo? 🐮 for Toddlers | Croco's Little World #Shorts",
 "Listen! Who says moo, moo? It's a little baby cow in the garden! Say moo with Croco!\n\nFor parents: say \"moo, moo\" together, then ask \"Who says moo?\" and let your child answer.\n\n#CrocosLittleWorld #GuessWithCroco #AnimalSounds #ToddlerLearning"),
("20261226-02","2026-12-26T17:00:00-07:00","Move with Croco 17: Blink Your Eyes! 👀 for Toddlers | Croco's Little World #Shorts",
 "Where are your eyes? Close, open, and blink, blink, blink with Croco!\n\nFor parents: face your child, close and open your eyes slowly, and name them together: \"These are my eyes!\"\n\n#CrocosLittleWorld #MoveWithCroco #BodyParts #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-26/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
