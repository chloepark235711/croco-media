import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
EPS=[("20261201-01","2026-12-01T12:00:00-07:00","Guess with Croco 12: Who Says Woof? 🐶 for Toddlers | Croco's Little World #Shorts",
"Who is behind the bush? A little puppy! What does the puppy say? Woof!\nFor parents: point to a dog in a book or on a walk and ask \"What does the puppy say?\" — then say woof together.\n#CrocosLittleWorld #GuessWithCroco #AnimalSounds #ToddlerLearning"),
("20261201-02","2026-12-01T17:00:00-07:00","Croco & Pebble 9: Are You Okay? 🧱 for Toddlers | Croco's Little World #Shorts",
"Oops! The blocks fell! Croco asks, \"Are you okay?\" and helps Pebble.\nFor parents: when a friend has a little oops, practice asking \"Are you okay?\" and offering help together.\n#CrocosLittleWorld #CrocoAndPebble #KindnessForKids #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-01/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
