import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep_base import *
CM="Croco keeps his mouth softly closed in a gentle smile for the whole clip, lips together, no open mouth, no laughing, no tongue, no talking, no lower teeth, both eyes stay wide open and sparkly, no winking, no sleepy or half-closed eyes, "
STILL="slow gentle in-place motion only, no jumping, no running, no falling, no climbing, no spinning, "
FRONT="no side view, no profile view of Croco, Croco never turns sideways, "
PB="Pebble never goes inside the shell, no tan or beige shell, no clothing on Pebble, no angry faces, no crying, no tears, no sad faces, "
PBP=" Pebble is much smaller than Croco and sits on four short stubby legs."
G="sunny pastel garden with soft green grass and round flower bushes"
R="cozy sunny pastel playroom with a soft round rug and soft pastel cushions"
HEN="The hen is one small round chubby toy-like baby hen with soft fluffy white feathers, a tiny soft red comb, a tiny rounded orange beak that stays closed, big round friendly black eyes with white highlights, short orange legs, not resembling any franchise chicken, it stands calmly on the grass and only gently bobs its head, no flapping, no running, no pecking, no eggs, exactly one Croco and one hen, no other animals, no farm machinery, no fence, "
TED="The teddy bear is one plain small soft light-brown toy teddy with its two small eyes gently closed as if sleeping, lying still on a soft pastel cushion under a tiny soft blue blanket, no clothing, no bow, no ribbon, not resembling any franchise bear, the teddy never moves by itself, exactly one teddy, "
EP={}
EP["20261219-01"]=[
 (4,False,CM+FRONT+HEN+STILL+COMMON,f"in a {G}, a frontal close-up of Croco's face and shoulders from the very first frame, his round face, short rounded snout, rosy cheeks and big sparkly eyes facing the camera, one small round fluffy white baby hen peeks out from behind a round green bush just beside his shoulder, Croco slowly lifts one hand to his ear in a gentle listening gesture and looks curiously toward the hen. Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,False,CM+FRONT+HEN+STILL+COMMON,f"in a {G}, a medium frontal shot: Croco stands on the grass on the left side with his body and face turned toward the camera the whole time, and on the right side one small round fluffy white baby hen stands on the grass and gently bobs its head, Croco points softly toward the hen with one hand, then rests the hand on his tummy. Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+FRONT+HEN+STILL+COMMON,f"in a {G}, Croco crouches gently on the grass facing the camera, full upper body visible, beside him the small round fluffy white baby hen, much smaller than Croco, stands calmly and gently bobs its head, both look happy, Croco sways very slowly side to side in place. Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
EP["20261219-02"]=[
 (4,False,CM+FRONT+TED+STILL+"exactly one Croco, no other characters, "+COMMON,f"in a {R}, a frontal close-up of Croco's face and shoulders from the very first frame, his round face, short rounded snout, rosy cheeks and big sparkly eyes facing the camera, a small sleeping teddy bear lies on a soft cushion just beside his shoulder, Croco slowly lifts one finger up near his closed smiling mouth in a gentle shh gesture and glances softly at the sleeping teddy. Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,True,CM+FRONT+PB+TED+STILL+"exactly one Croco, exactly one Pebble, "+COMMON,f"in a {R}, a medium frontal shot: Croco and Pebble sit side by side on the soft round rug facing the camera, a small sleeping teddy bear lies on a soft cushion in front of them, Croco and Pebble look at each other and nod very slowly and quietly, both with gentle smiles.{PBP} Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+FRONT+TED+STILL+"exactly one Croco, no other characters, "+COMMON,f"in a {R}, a medium frontal shot of Croco kneeling softly on the round rug facing the camera, the small sleeping teddy bear lies on a soft cushion in front of him, Croco very slowly and gently pulls the tiny soft blue blanket up over the teddy, then folds his hands and smiles proudly. Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[None if s is None else build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
