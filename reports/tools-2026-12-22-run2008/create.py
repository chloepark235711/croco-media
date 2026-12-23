import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261223-01","2026-12-23T12:00:00-07:00","Guess with Croco 23: Soft or Hard? ☁️ for Toddlers | Croco's Little World #Shorts",
 "Is it soft or hard? Touch the pillow and tap the block with Croco!\n\nFor parents: find one soft thing and one hard thing at home, touch them together and ask \"soft or hard?\"\n\n#CrocosLittleWorld #GuessWithCroco #Opposites #ToddlerLearning"),
("20261223-02","2026-12-23T17:00:00-07:00","Move with Croco 16: Pat Your Cheeks! 😊 for Toddlers | Croco's Little World #Shorts",
 "Where are your cheeks? Pat, pat, pat with Croco! Now stop — hands down!\n\nFor parents: sit face to face, pat your own cheeks softly and say \"stop!\" — it teaches a body part, gentle touch and listening.\n\n#CrocosLittleWorld #MoveWithCroco #BodyParts #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-23/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
