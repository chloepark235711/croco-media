import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep_base import *
CM="Croco keeps his mouth softly closed in a gentle smile for the whole clip, lips together, no open mouth, no laughing, no tongue, no talking, no lower teeth, no middle front teeth, both eyes stay wide open and sparkly, no winking, no sleepy or half-closed eyes, his head is smooth and round with no ears and no bumps, "
STILL="slow gentle in-place motion only, no jumping, no running, no falling, no climbing, no spinning, "
FRONT="no side view, no profile view of Croco, Croco never turns sideways, "
ONE="exactly one Croco, no other characters, exactly two arms and two legs, no kicking, no standing up, no hitting, no metal buckles, no clasps, plain orange straps with one round wooden button on each side, "
OBJ="the pillow is one plain fluffy round cloud-soft pastel-blue pillow with no face and no pattern, the block is one plain smooth light-brown wooden cube with rounded corners and no letters, no numbers and no pattern, the objects never move by themselves, "
R="cozy sunny pastel playroom with a soft round cream rug and pastel cushions"
SIT="sitting on the soft round rug facing the camera with his short legs in front of him, so the two wooden buttons and the yellow star on the front pocket of his orange overalls stay clearly visible"
E=" Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."
F="his big round face, short rounded snout, rosy cheeks and big sparkly eyes facing the camera"
EP={}
EP["20261223-01"]=[
 (4,False,CM+FRONT+OBJ+"no wooden block, "+STILL+ONE+COMMON,f"in a {R}, a frontal close shot from the very first frame: Croco sits on the rug, {F}, one plain fluffy round pastel-blue pillow already rests upright on the rug beside him at the left side of the picture from the very first frame, not covering his overalls, and he softly and slowly presses the pillow with one hand so it squishes a little, his face never touches the pillow, his cheeks keep the same soft pale-pink color the whole time, both wooden buttons and the yellow star on his front pocket stay visible."+E),
 (4,False,CM+FRONT+OBJ+"no pillow, "+STILL+ONE+COMMON,f"in a {R}, a medium frontal shot: Croco is {SIT}, {F}, one plain smooth light-brown wooden cube sits on the rug beside him at the right side of the picture, not covering his overalls, his nearest hand already rests on top of the cube from the very first frame and he slowly and softly taps the top of the cube with that hand, tap, tap, the cube stays solid and still, he keeps looking at the camera with the same unchanged closed smile, his lips stay together the whole time with no dark gap in the mouth."+E),
 (4,False,CM+FRONT+OBJ+STILL+ONE+COMMON,f"in a {R}, a medium frontal shot: Croco is {SIT}, {F}, the fluffy pastel-blue pillow is on the rug on the left side of the picture and the light-brown wooden cube is on the rug on the right side of the picture, he rests one hand softly on the pillow and the other hand on the cube, and slowly tilts his head a little, happy and proud."+E)]
EP["20261223-02"]=[
 (4,False,CM+FRONT+STILL+ONE+COMMON,f"in a {R}, a frontal close shot from the very first frame: Croco sits on the rug, {F}, he already holds one small round hand softly on each rosy cheek from the very first frame, his mouth and snout are not covered, and he gently sways his head a tiny bit, the yellow star on his front pocket stays visible."+E),
 (4,False,CM+FRONT+STILL+ONE+COMMON,f"in a {R}, a medium close frontal shot: Croco is {SIT}, {F}, he slowly and softly pats both of his chubby rosy cheeks with both small round hands, lifting his hands just a little and patting again in a slow even rhythm, pat, pat, pat, his mouth and snout are not covered."+E),
 (4,False,CM+FRONT+STILL+ONE+COMMON,f"in a {R}, a medium frontal shot, full body visible: Croco is {SIT}, {F}, both hands rest still in his lap below the pocket, he sits calm and still like a happy statue, then very slowly tilts his head a little to one side, proud and happy."+E)]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
