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
BLK="plain smooth soft {} building blocks, one solid color, no letters, no faces"
TW="the towers stay completely still, no falling, no wobbling, no blocks near his face, no other toys, no zoom, no cut, no camera change, no parted lips,"
EP["20261231-01"]=[
 (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly one tower, no yellow blocks, "+TW,f"in a {R}, {LOCKED}a frontal close shot of Croco's face and upper body in the left and middle part of the frame from the very first frame, {F}, {HEAD}, he sits on the rug with his hands in his lap, and right beside him on the right side of the frame stands one tall straight tower of five {BLK.format('sky-blue')}, stacked neatly, the tower is as tall as the top of his head, Croco sits {CALM}, lips closed from the very first frame, {VIS}."+E),
 (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly one small tower of two blocks, no blue blocks, "+TW,f"in a {R}, {LOCKED}a frontal close-medium shot of Croco's face and upper body, {F}, {HEAD}, he sits on the rug with his hands in his lap, and on the rug right in front of him at the bottom of the frame stands one very short little tower made of only two {BLK.format('yellow')}, one on top of the other, it only reaches his knees, Croco sits {CALM}, lips closed from the very first frame, {VIS} above the little tower."+E),
 (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly two towers, one tall sky-blue tower and one short yellow tower, "+TW,f"in a {R}, {LOCKED}a frontal medium shot with his whole body inside the frame: Croco sits on the rug in the center facing the camera, {F}, {HEAD}, his hands rest in his lap, on the left side of the frame stands one tall straight tower of five {BLK.format('sky-blue')} reaching the top of his head, and on the right side of the frame stands one very short tower of only two {BLK.format('yellow')}, both towers fully inside the frame, Croco rests {CALM}, lips closed from the very first frame, {VIS}."+E)]
MV="no objects in his hands, no toys, no clapping, no fast motion, no sparkles, no zoom, no cut, no parted lips, "
EP["20261231-02"]=[
 (4,False,CM+FRONT+ONE+MV+STILL+COMMON+T+" no hands visible, no hands in front of the body,",f"in a {R}, {LOCKED}a frontal close shot of Croco's face and upper body from the very first frame, {F}, {HEAD}, he sits on the rug with both short arms already tucked behind his back, so both hands are completely hidden behind him and nothing covers his tummy, Croco holds this playful hiding pose {CALM}, lips closed from the very first frame, {VIS}."+E),
 (4,False,CM+FRONT+ONE+MV+STILL+COMMON+T+" no crossed arms, no hands covering the star,",f"in a {R}, {LOCKED}a frontal medium shot with his whole body and both hands inside the frame and empty space on the left and right: Croco sits on the rug facing the camera, {F}, {HEAD}, from the very first frame both short arms are held out to the sides at chest height showing two open empty hands with palms to the camera, Croco holds this pose {CALM}, lips closed from the very first frame, {VIS}."+E),
 (4,False,CM+FRONT+ONE+MV+STILL+COMMON+T+" no crossed arms, no hands covering the star, no hands near the face,",f"in a {R}, {LOCKED}a frontal medium shot with his whole body inside the frame and empty space on the left and right: Croco sits on the rug facing the camera, {F}, {HEAD}, his two open hands start out at the left and right sides of his body and very slowly and smoothly move behind his back until both hands are hidden behind him, then he stays still, only the arms move, his face stays {CALM}, lips closed from the very first frame, {VIS}."+E)]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
