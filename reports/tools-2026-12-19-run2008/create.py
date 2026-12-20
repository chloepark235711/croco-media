import json,sys
sys.path.insert(0,sys.path[0]); from gql import gql
P="For parents:"
EPS=[("20261219-01","2026-12-19T12:00:00-07:00","Guess with Croco 20: Who Says Cluck? 🐔 for Toddlers | Croco's Little World #Shorts",
 "Listen! Who says cluck? It's a little hen in the garden! Say cluck with Croco!\n\nFor parents: say \"cluck, cluck\" together, then ask \"Who says cluck?\" — let your child point to the hen and answer.\n\n#CrocosLittleWorld #GuessWithCroco #AnimalSounds #ToddlerLearning"),
("20261219-02","2026-12-19T17:00:00-07:00","Croco & Pebble 16: Let's Whisper! 🧸 for Toddlers | Croco's Little World #Shorts",
 "Shh! Teddy is sleeping. Croco and Pebble use quiet voices. Can you whisper too?\n\nFor parents: when someone is sleeping, practice \"whisper voices\" together — say shh and talk softly. It builds voice control.\n\n#CrocosLittleWorld #CrocoAndPebble #QuietVoice #ToddlerLearning")]
q='''mutation($i:CreatePostInput!){ createPost(input:$i){ __typename ... on PostActionSuccess { post { id status dueAt text metadata{ ... on YoutubePostMetadata { title type madeForKids privacy } } assets{ __typename type source status } } } ... on InvalidInputError { message } ... on UnexpectedError { message } ... on LimitReachedError { message } ... on UnauthorizedError { message } ... on NotFoundError { message } ... on RestProxyError { message } } }'''
res={}
for e,due,title,text in EPS:
    assert len(title)<=85,(title,len(title))
    url=f"https://raw.githubusercontent.com/chloepark235711/croco-media/inbox/clips/2026-12-19/{e}/final-{e}.mp4"
    i={"channelId":"6b07ee6b8541f09ecbac9a8f","schedulingType":"automatic","mode":"customScheduled","dueAt":due,"saveToDraft":True,"needsApproval":False,"text":text,"assets":[{"video":{"url":url}}],
       "metadata":{"youtube":{"type":"short","title":title,"categoryId":"27","madeForKids":True,"privacy":"public","isAiGenerated":False,"notifySubscribers":True}}}
    r=gql(q,{"i":i}); res[e]=r; print(e,len(title),json.dumps(r,ensure_ascii=False)[:900])
json.dump(res,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
