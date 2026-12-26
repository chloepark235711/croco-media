import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261226-01","2026-12-26T12:00:00-07:00","Guess with Croco 26: Full or Empty? 🧺 for Toddlers | Croco's Little World #Shorts",
 "Look in the basket! Is it full or empty? Guess with Croco!\n\nFor parents: fill a small basket with soft toys, then take them out together and say \"full\" and \"empty.\"\n\n#CrocosLittleWorld #GuessWithCroco #Opposites #ToddlerLearning"),
("20261226-02","2026-12-26T17:00:00-07:00","Croco & Pebble 20: Share the Umbrella! ☔ for Toddlers | Croco's Little World #Shorts",
 "Drip, drop! It's raining! Croco makes room for Pebble under the umbrella.\n\nFor parents: on a rainy day, invite your child under your umbrella and practice saying \"Come under! We can share!\"\n\n#CrocosLittleWorld #CrocoAndPebble #Kindness #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-26/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
