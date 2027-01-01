import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20270101-01","2027-01-01T12:00:00-07:00","Guess with Croco 32: Same or Different? 🟨 for Toddlers | Croco's Little World #Shorts",
 "Two blocks! Are they the same, or are they different? Look and guess with Croco!\n\nFor parents: put two socks or two blocks side by side and ask, \"Are they the same or different?\"\n\n#CrocosLittleWorld #GuessWithCroco #SameOrDifferent #ToddlerLearning"),
("20270101-02","2027-01-01T17:00:00-07:00","Croco & Pebble 23: You Choose! 🔵 for Toddlers | Croco's Little World #Shorts",
 "A red ball and a blue ball! Croco lets Pebble choose first. What a kind friend!\n\nFor parents: hold out two toys and say, \"You choose!\" Giving a choice helps little ones practice kind sharing.\n\n#CrocosLittleWorld #CrocoAndPebble #Kindness #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2027-01-01/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
