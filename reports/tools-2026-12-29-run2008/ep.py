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
BALL="plain smooth soft {} ball, one solid color with no pattern and no face"
BN="the ball stays completely still, no rolling, no bouncing, no floating, no ball near his face or nose, no zoom, no cut, no camera change,"
EP["20261230-01"]=[
 (4,False,CM+FRONT+ONE1+SMOOTH+STILL+BODY+COMMON+T+" exactly one ball, "+BN,f"in a {R}, {LOCKED}a frontal close shot of Croco's face and upper body from the very first frame, {F}, he sits on the rug and one big {BALL.format('yellow')} rests on the rug right in front of him at the bottom of the frame, very near to him, both his hands already rest gently on top of the ball, the ball is below his front pocket, Croco sits {CALM}, {VIS} above the ball."+E),
 (4,False,CM+FRONT+ONE1+SMOOTH+STILL+BODY+COMMON+T+" exactly one ball, no yellow ball, no ball on the rug, "+BN,f"in a long {R}, {LOCKED}a medium frontal shot: Croco sits on the rug in the lower left half of the frame facing the camera, {F}, his hands rest in his lap, the room is very deep behind him, and far away at the back of the room on the right side, on the empty floor next to the far wall, one small-looking {BALL.format('sky-blue')} rests alone, clearly far behind Croco with lots of empty floor between them, everything in sharp focus, Croco holds this pose {CALM}, {VIS}."+E),
 (4,False,CM+FRONT+ONE1+SMOOTH+STILL+BODY+COMMON+T+" exactly two balls, one yellow and one sky-blue, "+BN,f"in a long {R}, {LOCKED}a medium frontal shot from slightly above: Croco sits on the rug in the middle left of the frame facing the camera, {F}, his hands rest in his lap, one big {BALL.format('yellow')} rests on the rug right beside his feet at the front, very near and large, and one {BALL.format('sky-blue')} rests far away at the back of the deep room on the right side by the far wall, looking small in the distance with lots of empty floor in between, everything in sharp focus, Croco rests {CALM}, {VIS}."+E)]
BASK="big round plain light woven basket filled with soft pastel cushions"
BK="exactly one basket, no lifting, nothing falls out of the basket, no zoom, no cut, no camera change,"
EP["20261230-02"]=[
 (4,False,CM+FRONT+ONE1+SMOOTH+STILL+BODY+COMMON+T+" no turtle, "+BK,f"in a {R}, {LOCKED}a frontal close shot of Croco's face and upper body from the very first frame, {F}, he sits on the rug and a {BASK} stands on the rug in front of him at the bottom of the frame, low enough that it only reaches his tummy, both his hands already rest on the rim of the basket, the basket does not move, Croco sits {CALM}, {VIS} above the basket."+E),
 (4,True,CM+FRONT+SMOOTH+STILL+BODY+COMMON+T+" exactly one Croco and exactly one Pebble, Pebble has exactly three spots on the shell and no spots on the head, belly or legs, Pebble does not stand upright, Pebble wears nothing, no segmented shell, no dark purple shell, no tan shell, "+BK,f"in a {R}, {LOCKED}a wide shot with both characters' whole heads and bodies fully inside the frame: a {BASK} stands on the rug in the center, Croco sits on the rug at the left side of the basket with his face and body turned to the camera, {F}, one hand resting on the basket rim, and Pebble stands on all four short legs at the right side of the basket at a three-quarter angle, smaller than Croco, one front foot touching the basket, the smooth lavender shell with three sky-blue round spots clearly visible, the basket slides very slowly and gently a tiny bit along the rug, both friends stay {CALM}, {VIS}."+E),
 (4,False,CM+FRONT+ONE1+SMOOTH+STILL+BODY+COMMON+T+" no turtle, "+BK,f"in a {R}, {LOCKED}a medium frontal shot with his whole body inside the frame: Croco sits on the rug facing the camera, {F}, the {BASK} stands right beside him on the right under a sunny window, one hand rests softly on the basket rim and the other hand rests in his lap, Croco holds this pose {CALM}, {VIS}."+E)]
HEAD="the top of his head is a plain smooth rounded green dome exactly like in the reference image"
EP["20261230-01"][1]=(4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly one ball, no yellow ball, no other toys, no parted lips, "+BN,f"in a very deep {R}, {LOCKED}a frontal close-medium shot of Croco's face and upper body in the lower left part of the frame, {F}, {HEAD}, he sits on the rug with his hands in his lap, and far behind him on the upper right side, on the empty wooden floor next to the far wall, one {BALL.format('sky-blue')} rests alone, looking very small in the distance, Croco holds this pose {CALM}, lips closed from the very first frame, {VIS}."+E)
EP["20261230-01"][2]=(4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly two balls, one yellow and one sky-blue, no other toys, no parted lips, no dark gap between the lips, "+BN,f"in a very deep {R}, {LOCKED}a frontal medium shot of Croco sitting on the rug in the left part of the frame facing the camera, {F}, {HEAD}, his hands rest in his lap, one big {BALL.format('yellow')} rests on the rug right in front of his feet, very near and large, and one {BALL.format('sky-blue')} rests far behind him on the upper right side on the empty wooden floor next to the far wall, looking tiny in the distance, Croco rests {CALM}, lips closed from the very first frame, {VIS}."+E)
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
