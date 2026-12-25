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
WIN="no sun with a face, no moon with a face, no twinkling, no stars on the wall, the window never opens, the sun and the moon never move, "
CUSH="the sun cushion is one plain soft round golden-yellow cushion with short soft rounded rays and no face, the moon cushion is one plain soft pale-cream crescent-moon cushion with no face, the cushions never move by themselves, "
BLK="every block is one plain smooth soft-foam cube with rounded corners, no letters, no numbers, no pattern, no face, the blocks never move by themselves, the tower never falls and stays still, "
PEB="Pebble keeps a tiny closed mouth the whole time with no teeth, Pebble's eyes stay open and round, Pebble's shell is lavender with three sky-blue spots, exactly one Pebble, exactly one Croco, no other animals, exactly two arms and two legs each, no standing up, no hitting, no metal buckles, no clasps, plain orange straps with one round wooden button on each side, "
EP["20261224-01"]=[
 (4,False,CM+FRONT+WIN+"no moon, no night, "+STILL+ONE+COMMON,f"daytime in a {R}, a frontal close shot from the very first frame: Croco sits on the rug, {F}, behind him at the upper right side of the picture is one big round-cornered window showing a bright light-blue day sky with one big plain round soft-yellow sun and one small white cloud, clearly visible beside his head from the very first frame, warm bright daylight, he gently sways his head a tiny bit, both wooden buttons and the yellow star on his front pocket stay visible."+E),
 (4,False,CM+FRONT+WIN+"no daylight, no yellow sun, not scary, not too dark, "+STILL+ONE+COMMON,f"calm night in a {R} lit by a soft warm lamp glow so his face is clear and bright, a medium close frontal shot: Croco is {SIT}, {F}, behind him at the upper right side of the picture is one big round-cornered window showing a deep-blue night sky with one big plain round pale-cream full moon, clearly visible beside his head from the very first frame, he very slowly tilts his head a little, calm and cozy."+E),
 (4,False,CM+FRONT+CUSH+"no window, "+STILL+ONE+COMMON,f"in a {R}, a medium frontal shot: Croco is {SIT}, {F}, the golden-yellow round sun cushion rests on the rug at the left side of the picture and the pale-cream crescent-moon cushion rests on the rug at the right side of the picture, not covering his overalls, he rests one hand softly on each cushion and slowly tilts his head a little, happy and proud."+E)]
EP["20261224-02"]=[
 (4,False,CM+FRONT+BLK+"exactly one block, no other blocks, "+STILL+ONE+COMMON,f"in a {R}, a frontal close shot from the very first frame: Croco sits on the rug, {F}, one single plain light-blue foam cube rests on the rug beside him at the right side of the picture, not covering his overalls, his nearest hand rests on top of the cube from the very first frame and he slowly and softly pats the top of the cube, both wooden buttons and the yellow star on his front pocket stay visible."+E),
 (4,True,CM+FRONT+BLK+PEB+"exactly two blocks, no third block, "+STILL+COMMON,f"in a {R}, a medium frontal shot: Croco sits on the left side and Pebble sits on the right side, both on the soft round rug facing the camera, {F}, between them on the rug stands a small low tower of exactly two cubes, a light-blue cube at the bottom and a soft-yellow cube on top, Pebble's small hand rests softly on top of the yellow cube and gently pats it, Croco watches calmly with his hands in his lap, the tower does not cover Croco's overalls."+E),
 (4,True,CM+FRONT+BLK+PEB+"exactly three blocks, no fourth block, "+STILL+COMMON,f"in a {R}, a medium frontal shot: Croco sits on the left side and Pebble sits on the right side, both on the soft round rug facing the camera, {F}, between them on the rug stands a small neat tower of exactly three cubes, a light-blue cube at the bottom, a soft-yellow cube in the middle and a soft-pink cube on top, lower than their eyes, Croco and Pebble gently sway their heads a tiny bit, happy and proud together, hands resting in their laps, the tower does not cover Croco's overalls."+E)]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
