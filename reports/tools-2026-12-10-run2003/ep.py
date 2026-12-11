import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep_base import *
CM="Croco keeps his mouth softly closed in a gentle smile for the whole clip, lips together, no open mouth, no laughing, no tongue, no talking, no lower teeth, both eyes stay wide open and sparkly, no winking, no sleepy or half-closed eyes, "
OWL="The owl is one small round fluffy light-brown baby owl with a cream chest, big round amber eyes, a tiny short beak and soft feathers, not resembling any franchise owl, it sits calmly on a low thick branch and only tilts its head gently, no flying, no flapping, exactly one Croco and one owl, the evening sky stays warm and soft, not dark, "
STILL="slow gentle in-place motion only, no jumping, no running, no falling, no climbing, no spinning, "
PB="Pebble's shell is lavender with exactly three sky-blue round spots and no tan or beige shell top, Pebble never goes inside the shell, no crying, no tears, no angry faces, exactly one Croco and one Pebble, "
GE="sunny pastel garden in the soft warm golden early-evening light with soft green grass, round flower bushes and a small leafy tree with a low thick branch"
EP={}
EP["20261211-01"]=[
 (4,False,CM+OWL+STILL+COMMON,f"in a {GE}, a frontal close-up of Croco's face and shoulders from the very first frame, his round face, short rounded snout and big sparkly eyes facing the camera, a small round fluffy baby owl sits on the low leafy branch just above his shoulder, Croco slowly lifts one hand to his ear in a gentle listening gesture and looks up curiously, Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,False,CM+OWL+STILL+COMMON,f"in a {GE}, a medium shot: Croco stands on the grass on the left side facing the camera, and on the low thick branch of the small leafy tree on the right side sits one small round fluffy baby owl with big round amber eyes, the owl slowly tilts its head to one side and then the other, Croco looks at the owl and points softly toward it with one hand, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+OWL+STILL+COMMON,f"in a {GE}, Croco stands close beside the low branch facing the camera, full upper body visible, the small round fluffy baby owl sits on the branch next to his head, both look happy, Croco sways very slowly side to side in place and the owl gently tilts its head, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
EP["20261211-02"]=[
 (4,False,CM.replace("both eyes stay wide open and sparkly, ","")+STILL+"exactly one Croco, exactly two hands with short fingers, "+COMMON,f"in a {R}, a frontal close-up of Croco's face and shoulders from the very first frame, his round face, short rounded snout and rosy cheeks facing the camera, he begins with both small hands softly covering his eyes, then slowly opens his hands to the sides to reveal his big sparkly round brown eyes in a happy peekaboo moment, Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,True,CM+PB+STILL+COMMON,f"in a {R}, Croco sits on the soft round rug on the left facing the camera, and on the right a big soft pastel pink cushion stands on the rug, Pebble slowly peeks out from behind the side of the cushion with a happy face, Croco looks at Pebble with a happy surprised sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,True,CM+PB+STILL+COMMON,f"in a {R}, Croco and Pebble sit side by side on the soft round rug facing the camera, both happy, Croco gently rocks side to side in place and Pebble looks up at him, warm friendly moment, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
T2="only two small rounded blunt baby teeth in total, no side teeth, no teeth near the mouth corners, no pointed tooth tips, "
EP["20261211-01r"]=[(4,False,T2+CM+OWL+STILL+COMMON,EP["20261211-01"][0][3].replace("Croco slowly lifts","Croco keeps his mouth gently closed and slowly lifts")),None,None]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[None if s is None else build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
