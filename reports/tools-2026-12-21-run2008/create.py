import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261221-01","2026-12-21T12:00:00-07:00","Guess with Croco 22: Who Says Gobble? 🦃 for Toddlers | Croco's Little World #Shorts",
 "Listen! Who says gobble, gobble? It's a little turkey in the garden! Say gobble with Croco!\n\nFor parents: say \"gobble, gobble\" together, then ask \"Who says gobble?\" — let your child point to the turkey and answer.\n\n#CrocosLittleWorld #GuessWithCroco #AnimalSounds #ToddlerLearning"),
("20261221-02","2026-12-21T17:00:00-07:00","Croco & Pebble 17: Water the Flower! 🌷 for Toddlers | Croco's Little World #Shorts",
 "The little flower is thirsty! Croco and Pebble help — drip, drip, drip! Grow, grow, grow!\n\nFor parents: give your child a small cup to water a plant together and say \"drip, drip\". Caring for a plant builds gentle helping habits.\n\n#CrocosLittleWorld #CrocoAndPebble #HelpingHands #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-21/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
