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
CALM="like a calm happy little statue, lips softly together, looking at the camera with happy sparkly eyes and only breathing softly"
ONE1="exactly one Croco, no other characters, nothing worn around the neck, no scarf on Croco's body, no hat, "
T=" no tapered teeth, no long teeth, no fangs,"
LONG="very long flat soft plain pastel-blue knitted scarf"
SHORT="very short small flat soft plain pastel-pink knitted scarf"
LOCKED="one single continuous locked camera shot, no zoom, no cut, "
VIS="the two wooden buttons and the yellow star on his front pocket stay clearly visible"
EP["20261229-01"]=[
 (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly one scarf, no pink scarf, the scarf stays flat on the rug, no lifting, no zoom, no cut,",f"in a {R}, {LOCKED}a frontal close shot of Croco's face and upper body from the very first frame, {F}, he sits on the rug and right in front of him at the bottom of the frame one {LONG} lies stretched out straight across the rug from the left side to the right side of the frame, both his hands already rest gently on the scarf, Croco sits {CALM}, {VIS} above the scarf."+E),
 (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly one scarf, no blue scarf, the scarf is very short, about as long as his two hands, it does not touch his face, no zoom, no cut,",f"in a {R}, {LOCKED}a medium frontal shot from a little farther away with his whole body inside the frame: Croco sits on the soft round rug facing the camera, {F}, on the rug right in front of his feet lies one {SHORT}, no longer than one of his feet, whole and fully inside the frame, his hands rest in his lap, Croco holds this pose {CALM}, {VIS}."+E),
 (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly two scarves, one long blue and one short pink, nothing moves by itself, no zoom, no cut, no camera change, no cropped scarves,",f"in a {R}, {LOCKED}a medium frontal shot from slightly above: Croco sits on the rug in the middle facing the camera, {F}, on the rug in front of his feet in the lower part of the frame two flat scarves lie straight and parallel, one above the other with a clear gap: one {LONG} spanning almost the whole width of the frame, and just below it one {SHORT} that is only a quarter as long, both fully inside the frame, Croco rests {CALM}, his hands in his lap, {VIS} above them."+E)]
MV="no objects in his hands, no clapping, no fast motion, no sparkles, both hands always fully inside the frame, no zoom, no cut, "
EP["20261229-02"]=[
 (4,False,CM+FRONT+ONE+MV+STILL+COMMON+T,f"in a {R}, {LOCKED}a frontal close shot of Croco's face and upper body from the very first frame, {F}, he sits on the rug with both palms already softly pressed together in front of his chest, just below his chin and above the front pocket, fingers pointing gently up, Croco holds this pose {CALM}, {VIS} below his hands."+E),
 (4,False,CM+FRONT+ONE+MV+STILL+COMMON+T,f"in a {R}, {LOCKED}a medium frontal shot from a little farther away with his whole body and both hands inside the frame and empty space on the left and right: Croco sits on the rug facing the camera, {F}, from the very first frame both his short arms are already held apart, one open hand out to the left and one open hand out to the right at chest height, palms toward each other, Croco holds this pose {CALM}, {VIS}."+E),
 (4,False,CM+FRONT+ONE+MV+STILL+COMMON+T,f"in a {R}, {LOCKED}a medium frontal shot from a little farther away with his whole body and both hands inside the frame: Croco sits on the rug facing the camera, {F}, his two open hands start apart at the left and right of his chest and very slowly and smoothly move toward each other until both palms softly touch in front of his chest above the front pocket, then stay together, only the arms move, his face stays {CALM}, {VIS}."+E)]
SMOOTH="the top of his head is completely smooth, no horn, no spike, no crest on the head, "
TINY="tiny flat pastel-pink knitted doll scarf, a simple small straight rectangle strip only as long as one of Croco's hands is wide"
EP["20261229-01"][1]=(4,False,CM+FRONT+ONE1+SMOOTH+STILL+BODY+COMMON+T+" no knot, no bow, no bow tie, no folds, exactly one tiny scarf, no blue scarf, no zoom, no cut,",f"in a {R}, {LOCKED}a medium frontal shot from a little farther away with his whole body inside the frame: Croco sits on the soft round rug facing the camera, {F}, on the empty rug in front of him, centered, lies one {TINY}, lying completely flat with wide empty rug on both sides of it, his hands rest in his lap, Croco holds this pose {CALM}, {VIS}."+E)
EP["20261229-01"][2]=(4,False,CM+FRONT+ONE1+SMOOTH+STILL+BODY+COMMON+T+" no knot, no bow, no folds, no rolled scarf, the pink one never reaches the edges, nothing moves by itself, no zoom, no cut, no camera change,",f"in a {R}, {LOCKED}a medium frontal shot from slightly above: Croco sits on the rug in the middle facing the camera, {F}, on the rug in front of his feet one very long thin flat pastel-blue knitted scarf lies stretched straight across the whole width of the frame, and in front of it, in the center near the bottom of the frame, lies one {TINY}, with wide empty cream rug on its left side and on its right side, so the blue one is clearly very long and the pink one is clearly very short, Croco rests {CALM}, his hands in his lap, {VIS} above them."+E)
EP["20261229-02"][1]=(4,False,CM+FRONT+ONE+SMOOTH+MV+STILL+COMMON+T+" no cropped hands, no arms stretched wide, no parted lips, no dark gap between the lips,",f"in a {R}, {LOCKED}a medium frontal shot from farther away with his whole body small in the center and clear empty space on the left and right: Croco sits on the rug facing the camera, {F}, from the very first frame his two open hands are already held apart beside his shoulders, palms facing the camera, elbows bent and close to his body, both hands whole and well inside the frame, his lips are firmly closed, Croco holds this pose {CALM}, {VIS}."+E)
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
