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
BODY="exactly two arms and two legs, no metal buckles, no clasps, plain orange straps with one round wooden button on each side, "
BOX="plain smooth pastel-pink square gift box"
ONE1="exactly one Croco, no other characters, no faces on the box or flowers, "
OBJ="the box stays the same size, shape and color, nothing moves by itself, no throwing, nothing jumps out, no ribbon, no bow, no pattern, "
CALM="Croco rests like a calm happy little statue, looking into the camera and only breathing softly"
EP["20261227-01"]=[
 (4,False,CM+FRONT+ONE1+OBJ+STILL+BODY+COMMON+" the box stays closed for the whole clip, no flowers visible, exactly one box,",f"in a {R}, a frontal close shot of Croco's face and upper body from the very first frame, {F}, he sits on the rug and right in front of him at the bottom of the frame stands one low {BOX} with its flat matching lid fully closed on top, Croco sits like a calm happy little statue, lips softly together, with one hand already resting on the closed lid, looking at the camera with happy curious eyes and only breathing softly, the wooden buttons and the yellow star on his front pocket stay visible above the box."+E),
 (4,False,CM+FRONT+ONE1+OBJ+STILL+BODY+COMMON+" exactly one box, the lid is not on the box, flowers stay completely still,",f"in a {R}, a medium frontal shot from slightly above: Croco sits on the rug facing the camera, {F}, right in front of his feet stands one single low {BOX}, wide open without its lid, filled with a few big simple soft pastel yellow and white flowers clearly visible inside, the flat matching pink lid lies on the rug beside the box, Croco slowly points one hand down at the open box, the wooden buttons and the yellow star on his front pocket stay clearly visible."+E),
 (4,False,CM+FRONT+ONE1+OBJ+STILL+BODY+COMMON+" no tapered teeth, no long teeth, no fangs, exactly two boxes, the left box stays closed, the right box stays open, no flowers on the left box,",f"in a {R}, a medium frontal shot from slightly above: Croco sits on the rug in the middle facing the camera, {F}, in front of his feet two small low matching {BOX}es stand side by side on the rug with a clear gap between them, both fully inside the frame: the left box is closed with its flat matching pink lid on top, the right box is wide open without a lid and filled with a few big simple soft pastel yellow and white flowers clearly visible inside, {CALM}, his hands in his lap, the wooden buttons and the yellow star on his front pocket stay visible above the boxes."+E)]
HUG="exactly one Croco, no other characters, no toys, no loose objects near Croco, no hearts, no blanket, "
EP["20261227-02"]=[
 (4,False,CM+FRONT+HUG+STILL+BODY+COMMON,f"in a {R}, a frontal close shot of Croco's face and upper body from the very first frame, {F}, {SIT}, both short arms are already held open out to the sides from the very first frame, palms facing forward, like an invitation for a hug, Croco holds this pose like a calm happy little statue, lips softly together, looking at the camera with happy eyes and only breathing softly, both whole arms and hands stay inside the frame."+E),
 (4,False,CM+FRONT+HUG+STILL+BODY+COMMON,f"in a {R}, a medium frontal shot: Croco sits on the soft round rug facing the camera, {F}, he starts with both short arms a little open and slowly folds them softly across his chest into a gentle cozy self-hug, then holds the hug like a calm happy little statue, lips softly together, the yellow star on his front pocket stays clearly visible below his arms."+E),
 (4,False,CM+FRONT+HUG+STILL+BODY+COMMON+" no tapered teeth, no long teeth, no fangs,",f"in a {R}, a medium frontal shot from a little farther away with his whole body inside the frame: Croco sits on the soft round rug facing the camera, {F}, both short arms already folded softly across his round tummy in a cozy self-hug just below the yellow star, he holds the hug and rocks very slowly and slightly side to side in place, calm and happy, the two wooden buttons and the yellow star stay clearly visible above his arms."+E)]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
