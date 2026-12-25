import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep_base import *
CM="Croco keeps his mouth softly closed in a gentle smile for the whole clip, lips together, no open mouth, no laughing, no tongue, no talking, no lower teeth, no middle front teeth, both eyes stay wide open and sparkly, no winking, no sleepy or half-closed eyes, his head is smooth and round with no ears and no bumps, "
STILL="slow gentle in-place motion only, no jumping, no running, no falling, no climbing, no spinning, "
FRONT="no side view, no profile view of Croco, Croco never turns sideways, "
ONE="exactly one Croco, no other characters, exactly two arms and two legs, no kicking, no standing up, no hitting, no metal buckles, no clasps, plain orange straps with one round wooden button on each side, "
R="cozy sunny pastel playroom with a soft round cream rug and pastel cushions"
SIT="sitting on the soft round rug facing the camera with his short legs in front of him, so the two wooden buttons and the yellow star on the front pocket of his orange overalls stay clearly visible"
E=" Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."
F="his big round face, short rounded snout, rosy cheeks and big sparkly eyes facing the camera"
EP={}
G="sunny pastel garden with soft green grass and round flower bushes"
COW="The cow is one small round chubby toy-like baby cow with soft short cream-white fur and a few big rounded soft-brown patches, a soft pale-pink muzzle, two small soft floppy ears, no horns, big round friendly black eyes with white highlights, its mouth stays closed, not resembling any franchise cow, no bell, no collar, no ear tag, no bow, no clothing, no udder, it stands calmly on the grass and only gently moves its ears, no kicking, no running, exactly one Croco and one baby cow, no other animals, no fence, no farm machinery, "
BODY="exactly two arms and two legs, no metal buckles, no clasps, plain orange straps with one round wooden button on each side, "
EP["20261225-01"]=[
 (4,False,CM+FRONT+COW+STILL+BODY+COMMON,f"in a {G}, a frontal close shot of Croco's face and upper body from the very first frame, {F}, one small round cream-white baby cow with soft-brown patches peeks out from behind a round green bush just beside his shoulder and gently wiggles its floppy ears, Croco slowly lifts one hand beside his cheek in a gentle listening gesture, both wooden buttons and the yellow star on his front pocket stay visible."+E),
 (4,False,CM+FRONT+COW+STILL+BODY+COMMON,f"in a {G}, a medium frontal shot: Croco stands on the grass on the left side with his body and face turned toward the camera the whole time, {F}, and on the right side one small round cream-white baby cow with soft-brown patches stands on the grass facing the camera and gently wiggles its floppy ears, Croco points softly toward the cow with one hand, then rests the hand on his tummy below the pocket, the yellow star embroidered on the front pocket of his orange overalls stays clearly visible the whole time."+E),
 (4,False,CM+FRONT+COW+STILL+BODY+COMMON,f"in a {G}, a medium frontal shot: Croco sits on the grass facing the camera, {F}, his hands rest in his lap, right beside him the small round cream-white baby cow with soft-brown patches, a little smaller than Croco, stands calmly facing the camera and gently wiggles its floppy ears, both look happy, Croco sways very slowly side to side in place, the yellow star on his front pocket and both wooden buttons stay clearly visible."+E)]
CB=CM.replace("both eyes stay wide open and sparkly, no winking, no sleepy or half-closed eyes, ","both eyes always move together, no winking with one eye, no sleepy sad eyes, no tears, no eyelashes, ")
assert CB!=CM
ONLY="exactly one Croco, no other characters, no objects in his hands, no fingers touching or poking his eyes, "
EP["20261225-02"]=[
 (4,False,CM+FRONT+ONLY+STILL+ONE+COMMON,f"in a {R}, a frontal close shot from the very first frame: Croco sits on the rug, {F}, both big round eyes wide open and sparkly, he slowly lifts both small hands and rests them softly on his rosy cheeks below his eyes, never covering his mouth or his eyes, looking happily into the camera."+E),
 (4,False,CB+FRONT+ONLY+STILL+ONE+COMMON,f"in a {R}, a frontal close shot: Croco sits on the rug, {F}, hands resting in his lap, he starts with both big eyes wide open, then slowly and softly closes both eyes together and keeps them gently closed for a moment with a calm happy face, then slowly opens both big sparkly eyes wide again, both wooden buttons and the yellow star on his front pocket stay visible."+E),
 (4,False,CB+FRONT+ONLY+STILL+ONE+COMMON,f"in a {R}, a medium frontal shot: Croco is {SIT}, {F}, hands resting in his lap, he slowly blinks both eyes together, open, closed, open, closed, open, calm and playful, and ends with both big sparkly eyes wide open."+E)]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
