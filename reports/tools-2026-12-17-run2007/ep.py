import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep_base import *
CM="Croco keeps his mouth softly closed in a gentle smile for the whole clip, lips together, no open mouth, no laughing, no tongue, no talking, no lower teeth, both eyes stay wide open and sparkly, no winking, no sleepy or half-closed eyes, "
WALK="slow calm walking only, no jumping, no running, no falling, no climbing, no spinning, "
STILL="slow gentle in-place motion only, no jumping, no running, no falling, no climbing, no spinning, "
FRONT="no side view, no profile view of Croco, Croco never turns sideways, "
G="sunny pastel garden with soft green grass and round flower bushes"
MOUSE="The mouse is one tiny round chubby soft-gray baby mouse with big round pink ears, a pink nose, big round friendly black eyes with white highlights, a tiny closed smile, short whiskers, soft fuzzy toy-like fur, not resembling any franchise mouse, it sits calmly on the grass beside one small round wedge-shaped yellow cheese block and only gently wiggles its nose and whiskers, no running, no jumping, no biting, no eating, exactly one Croco and one mouse, no other animals, "
PB="Pebble never goes inside the shell, no tan or beige shell, no clothing on Pebble, no angry faces, no crying, no tears, no sad faces, "
PBP=" Pebble is much smaller than Croco and stands on four short stubby legs."
GATE=" The garden gate is a small low round-topped white wooden garden gate that stays open, on flat ground."
GATEX="no tall fence, no steps, no stairs, no closing gate, no road, no cars, "
EP={}
R="cozy sunny pastel playroom with a soft round rug and soft pastel cushions"
MARCH="Croco marches slowly in place, lifting one short leg a little and then the other, both feet stay on the soft rug, arms swing softly, no jumping, no running, no falling, no spinning, no walking away, exactly one Croco, no other characters, "
BEE="The bee is one tiny round chubby toy-like baby bee with soft fuzzy yellow and light-brown stripes, two small round translucent pale wings, big round friendly black eyes with white highlights, a tiny closed smile, no stinger, no sharp parts, not resembling any franchise bee, it hovers very slowly and gently above the flower and never touches Croco, exactly one Croco and one bee, no other insects, no swarm, "
FLOWER=" The flower is one big round soft pink flower with a yellow center on a short green stem growing from the grass."
EP["20261218-01"]=[
 (4,False,CM+FRONT+MARCH+COMMON,f"in a {R}, a frontal close-up of Croco from the chest up from the very first frame, his round face, short rounded snout, rosy cheeks and big sparkly eyes facing the camera, Croco starts marching slowly in place, his shoulders bob gently up and down with each small step and his short arms swing softly, Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,False,CM+FRONT+MARCH+COMMON,f"in a {R}, a medium frontal shot of Croco from head to toe standing on the soft round rug facing the camera, Croco marches slowly in place, lifting one short leg a little and then the other, his short arms swing softly, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+FRONT+"Croco stands perfectly still like a statue, no jumping, no running, no falling, no spinning, exactly one Croco, no other characters, "+COMMON,f"in a {R}, a medium frontal shot of Croco from head to toe standing on the soft round rug facing the camera, Croco holds a funny still statue pose with both short arms stretched out to the sides and one foot lifted just a little, balancing calmly, then slowly puts the foot down and smiles proudly, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
EP["20261218-02"]=[
 (4,False,CM+FRONT+BEE+STILL+COMMON,f"in a {G}, a frontal close-up of Croco's face and shoulders from the very first frame, his round face, short rounded snout, rosy cheeks and big sparkly eyes facing the camera, one big round pink flower sits just beside his shoulder, Croco slowly lifts one hand to his ear in a gentle listening gesture and looks curiously toward the flower."+FLOWER+" Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,False,CM+FRONT+BEE+STILL+COMMON,f"in a {G}, a medium shot: Croco stands on the grass on the left side facing the camera, and on the right side one tiny round chubby toy-like baby bee hovers slowly above one big round pink flower, Croco looks at the bee and points softly toward it with one hand."+FLOWER+" Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+FRONT+BEE+STILL+COMMON,f"in a {G}, Croco crouches gently on the grass facing the camera, full upper body visible, beside him one big round pink flower, the tiny round chubby baby bee much smaller than Croco hovers slowly above the flower, both look happy, Croco sways very slowly side to side in place."+FLOWER+" Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
EP["20261218-02r"]=[None,(4,False,"Croco never turns his head toward the bee, Croco's face always looks straight at the camera, "+CM+FRONT+BEE+STILL+COMMON,f"in a {G}, a medium frontal shot: Croco stands on the grass on the left with his body and face turned toward the camera the whole time, and on the right side one tiny round chubby toy-like baby bee hovers slowly above one big round pink flower, Croco keeps looking at the camera and points softly toward the bee with one hand, then rests the hand on his tummy."+FLOWER+" Croco has a sweet smile with his mouth softly closed, vertical 9:16, steady frontal shot, slow gentle motion."),None]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[None if s is None else build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
