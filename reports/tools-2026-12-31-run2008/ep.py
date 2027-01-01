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
def two(a,b): return f"on the rug right in front of him, low at the bottom of the frame, sit two plain smooth soft cubes of exactly the same size, side by side with a small gap between them, {a}, {b}, no letters and no faces on them, barely as high as his feet"
def g(x,cubes,shot="close-medium shot"): return (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly two cubes, no third cube, "+x+CUBE,f"in a {R}, {LOCKED}a frontal {shot} of Croco sitting on the rug in the center facing the camera with his whole head inside the frame, {F}, {HEAD}, both hands rest low on his knees, {cubes}, Croco sits {CALM}, lips closed from the very first frame, {VIS} above the cubes."+E)
EP["20270101-01"]=[
 g("both cubes are yellow, no blue cube, ",two("the left cube is bright yellow","the right cube is the same bright yellow")),
 g("only one yellow cube and only one blue cube, ",two("the left cube is bright yellow","the right cube is sky-blue")),
 g("both cubes are sky-blue, no yellow cube, ",two("the left cube is sky-blue","the right cube is the same sky-blue"))]
BL="no third ball, no flying or rolling balls, no balls near the face, no red nose, no stripes on the balls, no other toys, no zoom, no cut, no camera change, no parted lips, no hands covering the buttons,"
PB=" exactly one Croco and exactly one Pebble, Pebble has exactly three spots on the shell and no spots on the head, belly or legs, Pebble does not stand upright, Pebble wears nothing, Pebble keeps the mouth closed, no segmented shell, no dark purple shell, no tan shell, no cropped heads, "
EP["20270101-02"]=[
 (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly two balls, one red and one blue, "+BL,f"in a {R}, {LOCKED}a frontal close-medium shot of Croco sitting on the rug in the center facing the camera with his whole head inside the frame, {F}, {HEAD}, both hands rest low on his knees, on the rug beside his left foot sits one small plain soft red ball and on the rug beside his right foot sits one small plain soft sky-blue ball, both balls low at the bottom of the frame and as high as his feet, Croco sits {CALM}, lips closed from the very first frame, {VIS}."+E),
 (4,True,CM+FRONT+STILL+BODY+COMMON+T+PB+" exactly two balls, one red and one blue, "+BL,f"in a {R}, {LOCKED}a wide shot with both characters' whole heads and bodies fully inside the frame and empty space on the left and right edges: Croco sits on the rug at the left side with his face and body turned to the camera, {F}, {HEAD}, his hands in his lap, and Pebble stands on all four short legs at the right side at a three-quarter angle, smaller than Croco, the smooth lavender shell with three sky-blue round spots clearly visible, on the rug in front of Croco lies one small plain soft red ball and on the rug in front of Pebble lies one small plain soft sky-blue ball, both friends stay {CALM}, {VIS}."+E),
 (4,True,CM+FRONT+STILL+BODY+COMMON+T+PB+" exactly one ball, no red ball, no second ball, "+BL,f"in a {R}, {LOCKED}a wide shot with both characters' whole heads and bodies fully inside the frame and empty space on the left and right edges: Croco sits on the rug at the left side with his face and body turned to the camera, {F}, {HEAD}, his hands in his lap, and Pebble stands on all four short legs at the right side at a three-quarter angle, smaller than Croco, one front foot resting gently on top of one small plain soft sky-blue ball on the rug, the smooth lavender shell with three sky-blue round spots clearly visible, both friends stay {CALM}, {VIS}."+E)]
EP["20270101-02"][1]=(4,True,CM+FRONT+STILL+BODY+COMMON+T+PB+" no fourth spot, no spot near the neck, no spot on the shell rim, no turquoise shell plates, exactly two balls, one red and one blue, no balls covering Pebble, "+BL,f"in a {R}, {LOCKED}a wide shot from a little farther away with both characters' whole heads and bodies fully inside the frame and wide empty space on the left and right edges: Croco sits on the rug at the left side with his face and body turned to the camera, {F}, {HEAD}, his hands in his lap, and Pebble stands on all four short legs at the right side at a three-quarter angle, smaller than Croco, the plain smooth lavender shell shows only three sky-blue round spots in total, one on top and two on the side, on the rug in front of Croco lies one small plain soft red ball and on the rug in front of Pebble lies one small plain soft sky-blue ball, both friends stay {CALM}, {VIS}."+E)
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
