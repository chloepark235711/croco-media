import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep_base import *
CM="Croco keeps his mouth softly closed in a gentle smile for the whole clip, lips together, no open mouth, no laughing, no tongue, no talking, no lower teeth, both eyes stay wide open and sparkly, no winking, no sleepy or half-closed eyes, "
STILL="slow gentle in-place motion only, no jumping, no running, no falling, no climbing, no spinning, "
FRONT="no side view, no profile view of Croco, Croco never turns sideways, "
G="sunny pastel garden with soft green grass and round flower bushes"
BUN="The bunny is one small round chubby toy-like cream-white baby bunny with soft fluffy fur, two short rounded floppy ears, big round friendly black eyes with white highlights, a tiny pink nose, mouth closed, no teeth, not resembling any franchise bunny, no clothing, no bow, it sits calmly, no hopping, no running, exactly one bunny, exactly one orange carrot with soft green leaves, "
P2="Croco's mouth stays softly closed in a gentle smile the whole time, no open mouth, no talking, no tongue, no lower teeth, Pebble's shell is lavender with three sky-blue spots and no tan or beige shell top, Pebble never goes inside the shell, Pebble is a turtle with no long ears, exactly one Croco, one Pebble and one bunny, no other characters, "
KN="exactly one Croco, no other characters, no toys in front of him, both arms and both legs always visible and correct, exactly two arms and two legs, no kicking, no standing up, no hitting, "
R="cozy sunny pastel playroom with a soft round cream rug and pastel cushions"
SIT="sitting on the soft round rug facing the camera with his short legs in front of him and his two round chubby knees gently bent and apart, so the wooden buttons and the yellow star on the front pocket of his orange overalls stay clearly visible"
EP={}
EP["20261222-01"]=[
 (4,False,CM+FRONT+STILL+KN+COMMON,f"in a {R}, a frontal close shot from the very first frame: Croco is {SIT}, his big round face, short rounded snout, rosy cheeks and big sparkly eyes fill the upper part of the picture and his two round knees are at the bottom, he softly places one hand on each knee and looks at the camera. Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,False,CM+FRONT+STILL+KN+COMMON,f"in a {R}, a medium frontal shot, full body visible: Croco is {SIT}, he slowly and softly taps both knees with both hands, lifting his hands just a little and patting down again in a slow even rhythm, tap, tap, tap. Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+FRONT+STILL+KN+COMMON,f"in a {R}, a medium frontal shot, full body visible: Croco is {SIT}, both hands rest still on his two knees, he sits calm and still like a happy statue, then very slowly tilts his head a little to one side, proud and happy. Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
EP["20261222-02"]=[
 (4,False,CM+FRONT+BUN+STILL+"exactly one Croco and one bunny, no turtle, no other animals, "+COMMON,f"in a {G}, a frontal close-up of Croco's face and shoulders from the very first frame, his round face, short rounded snout, rosy cheeks and big sparkly eyes facing the camera, right beside him one small round cream-white baby bunny sits on a low round tree stump looking up at him, Croco slowly lifts one orange carrot with green leaves in one hand beside his cheek to show it. Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,True,P2+FRONT+BUN+STILL+COMMON,f"in a {G}, a medium frontal shot: Croco sits on the grass on the left facing the camera, the small cream-white baby bunny sits on the grass in the middle, and Pebble stands on the grass on the right facing the camera and watching happily, Croco slowly holds out one orange carrot toward the bunny with one hand, and the bunny gently sniffs the tip of the carrot, the yellow star on the front pocket of Croco's orange overalls stays clearly visible the whole time. Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,True,P2+FRONT+BUN+STILL+COMMON,f"in a {G}, a medium frontal shot: Croco on the left and Pebble on the right sit side by side on the grass, both facing the camera, the small cream-white baby bunny sits between them holding the orange carrot in its two front paws and gently nibbles the tip with tiny soft movements, Croco and Pebble look at the bunny and then at the camera with proud gentle smiles, the yellow star on the front pocket of Croco's orange overalls stays clearly visible the whole time. Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
