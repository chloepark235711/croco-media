import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
EPS=[("20261130-01","2026-11-30T12:00:00-07:00","Move with Croco 7: Rock, Rock, Teddy! 🧸 for Toddlers | Croco's Little World #Shorts",
"Hug your teddy and rock, rock, rock with Croco!\nFor parents: hold a soft toy together and rock slowly side to side, saying \"rock, rock\" and \"gentle.\"\n#CrocosLittleWorld #MoveWithCroco #ToddlerMovement #ToddlerLearning"),
("20261130-02","2026-11-30T17:00:00-07:00","Guess with Croco 11: Who Says Meow? 🐱 for Toddlers | Croco's Little World #Shorts",
"Who is in the basket? A little kitten! What does the kitten say? Meow!\nFor parents: point to a cat in a book or outside and ask \"What does the kitten say?\" — then meow together.\n#CrocosLittleWorld #GuessWithCroco #AnimalSounds #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-11-30/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
