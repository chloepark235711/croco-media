import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261225-01","2026-12-25T12:00:00-07:00","Guess with Croco 24: Day or Night? ☀️ for Toddlers | Croco's Little World #Shorts",
 "Is it day or night? Look for the sun and the moon with Croco!\n\nFor parents: look out the window together in the morning and at bedtime and ask \"is it day or night?\"\n\n#CrocosLittleWorld #GuessWithCroco #DayAndNight #ToddlerLearning"),
("20261225-02","2026-12-25T17:00:00-07:00","Croco & Pebble 19: Build Together! 🧱 for Toddlers | Croco's Little World #Shorts",
 "One block, two blocks, three! Croco and Pebble build a tower together!\n\nFor parents: stack soft blocks one at a time and say \"my turn, your turn\" — it teaches teamwork and waiting.\n\n#CrocosLittleWorld #CrocoAndPebble #Teamwork #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-25/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
