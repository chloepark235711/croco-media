import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261228-01","2026-12-28T12:00:00-07:00","Guess with Croco 28: Heavy or Light? 🪶 for Toddlers | Croco's Little World #Shorts",
 "A big pumpkin and a soft feather! Which one is light? Guess with Croco!\n\nFor parents: let your child hold a soft sock and then a full water bottle, and say \"light\" and \"heavy\" together.\n\n#CrocosLittleWorld #GuessWithCroco #Opposites #ToddlerLearning"),
("20261228-02","2026-12-28T17:00:00-07:00","Croco & Pebble 21: Read Together! 📖 for Toddlers | Croco's Little World #Shorts",
 "Croco and Pebble look at a book together. Can you find the flower?\n\nFor parents: sit side by side with one picture book and take turns pointing at things you both see.\n\n#CrocosLittleWorld #CrocoAndPebble #Friendship #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-28/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
