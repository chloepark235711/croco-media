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
LOCKED="one single continuous locked camera shot, no zoom, no cut, "
VIS="the two wooden buttons and the yellow star on his front pocket stay clearly visible"
SMOOTH="the top of his head is completely smooth, no horn, no spike, no crest on the head, "
HEAD="the top of his head is a plain smooth rounded green dome exactly like in the reference image"
CUBE="no falling, no moving objects, the blocks stay completely still on the rug, no blocks near his face, no stacked blocks, no studs on the blocks, no other toys, no zoom, no cut, no camera change, no parted lips, no hands covering the buttons,"
def g(x,cubes): return (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" "+x+CUBE,f"in a {R}, {LOCKED}a frontal close-medium shot of Croco sitting on the rug in the center facing the camera with his whole head inside the frame, {F}, {HEAD}, both hands rest low on his knees, {cubes}, no letters and no faces on them, barely as high as his feet, Croco sits {CALM}, lips closed from the very first frame, {VIS} above the cubes."+E)
P="on the rug right in front of him, low at the bottom of the frame, sit exactly "
EP["20270102-01"]=[
 g("exactly three cubes, no fourth cube, only one red, only one yellow, only one blue, ",P+"three small plain smooth soft cubes of the same size in one row with small gaps between them, the left cube is soft red, the middle cube is bright yellow, the right cube is sky-blue"),
 g("exactly two cubes, no third cube, no yellow cube, the middle of the row stays empty, ",P+"two small plain smooth soft cubes of the same size with a wide empty space between them, the left cube is soft red, the right cube is sky-blue, the rug between them is empty"),
 g("exactly two cubes, no third cube, no blue cube, the right side of the row stays empty, ",P+"two small plain smooth soft cubes of the same size, the left cube is soft red, the middle cube is bright yellow, and the rug on the right side is empty")]
H="no toys, no objects, no zoom, no cut, no camera change, no parted lips, no clapping, no waving, no hands near the face,"
def m(x,pose): return (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" "+x+H,f"in a {R}, {LOCKED}a frontal medium shot of Croco sitting on the rug in the center facing the camera with his whole head and both knees inside the frame, {F}, {HEAD}, his short legs bent with two round green knees clearly visible in front, {pose}, lips closed from the very first frame, {VIS}."+E)
EP["20270102-02"]=[
 m("no moving hands, ",f"both hands rest softly flat on top of his two knees, one hand on each knee, Croco sits {CALM}"),
 m("no fast motion, ","at the start both hands rest softly on the sides of his round tummy, then only the two arms move: both hands slowly and gently slide down together and come to rest flat on top of his two knees, one hand on each knee, and stay there, while his head and face stay calm and still, looking at the camera with happy sparkly eyes"),
 m("no moving hands, hands below the star and not covering it, ",f"both hands rest softly flat on the lower sides of his round tummy beside the front pocket, Croco sits {CALM}")]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
