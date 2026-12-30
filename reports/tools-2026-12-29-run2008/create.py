import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261230-01","2026-12-30T12:00:00-07:00","Guess with Croco 30: Near or Far? 🟡 for Toddlers | Croco's Little World #Shorts",
 "One ball is near and one ball is far! Can you tell which is which? Guess with Croco!\n\nFor parents: put one toy close and one across the room, then ask, \"Which one is near? Which one is far?\"\n\n#CrocosLittleWorld #GuessWithCroco #Opposites #ToddlerLearning"),
("20261230-02","2026-12-30T17:00:00-07:00","Croco & Pebble 22: Push Together! 🧺 for Toddlers | Croco's Little World #Shorts",
 "The basket is so big! Croco and Pebble push it together. Teamwork is fun!\n\nFor parents: fill a light basket with soft toys and push it together, saying, \"Push, push, together!\"\n\n#CrocosLittleWorld #CrocoAndPebble #Teamwork #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-30/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
