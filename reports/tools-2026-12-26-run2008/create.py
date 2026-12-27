import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261227-01","2026-12-27T12:00:00-07:00","Guess with Croco 27: Open or Closed? 🎁 for Toddlers | Croco's Little World #Shorts",
 "Look at the box! Is it open or closed? Guess with Croco!\n\nFor parents: take a small box with a lid and let your child open and close it while you say \"open\" and \"closed.\"\n\n#CrocosLittleWorld #GuessWithCroco #Opposites #ToddlerLearning"),
("20261227-02","2026-12-27T17:00:00-07:00","Move with Croco 18: Hug Yourself! 🤗 for Toddlers | Croco's Little World #Shorts",
 "Open your arms and give yourself a big, soft hug with Croco!\n\nFor parents: a slow self-hug can be a calm little pause. Try it together and say \"slow and soft.\"\n\n#CrocosLittleWorld #MoveWithCroco #Feelings #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-27/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
