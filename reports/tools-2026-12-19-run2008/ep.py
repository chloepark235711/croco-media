import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep_base import *
CM="Croco keeps his mouth softly closed in a gentle smile for the whole clip, lips together, no open mouth, no laughing, no tongue, no talking, no lower teeth, both eyes stay wide open and sparkly, no winking, no sleepy or half-closed eyes, "
STILL="slow gentle in-place motion only, no jumping, no running, no falling, no climbing, no spinning, "
FRONT="no side view, no profile view of Croco, Croco never turns sideways, "
G="sunny pastel garden with soft green grass and round flower bushes"
R="cozy sunny pastel playroom with a soft round rug and soft pastel cushions"
DON="The donkey is one small round chubby toy-like baby donkey with soft light-gray fur, a pale cream muzzle, two long soft rounded ears, a short soft dark-gray mane, big round friendly black eyes with white highlights, its mouth stays closed, not resembling any franchise donkey, no bow, no stitches, no saddle, it stands calmly on the grass and only gently moves its ears, no kicking, no running, no rearing, exactly one Croco and one donkey, no other animals, no horse, no fence, no farm machinery, "
HANDS="Croco has exactly two short arms and two hands, each hand with short rounded fingers, no extra hands, no blur trails, "
EP={}
EP["20261220-01"]=[
 (4,False,CM+FRONT+DON+STILL+COMMON,f"in a {G}, a frontal close-up of Croco's face and shoulders from the very first frame, his round face, short rounded snout, rosy cheeks and big sparkly eyes facing the camera, one small round light-gray baby donkey with long soft ears peeks out from behind a round green bush just beside his shoulder, Croco slowly lifts one hand to his ear in a gentle listening gesture and looks curiously toward the donkey. Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,False,CM+FRONT+DON+STILL+COMMON,f"in a {G}, a medium frontal shot: Croco stands on the grass on the left side with his body and face turned toward the camera the whole time, and on the right side one small round light-gray baby donkey stands on the grass and gently wiggles its long soft ears, Croco points softly toward the donkey with one hand, then rests the hand on his tummy. Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+FRONT+DON+STILL+COMMON,f"in a {G}, Croco crouches gently on the grass facing the camera, full upper body visible, beside him the small round light-gray baby donkey, a little smaller than Croco, stands calmly and gently wiggles its long ears, both look happy, Croco sways very slowly side to side in place. Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
EP["20261220-02"]=[
 (4,False,CM+FRONT+HANDS+STILL+"exactly one Croco, no other characters, no objects in his hands, "+COMMON.replace(" no waving.",""),f"in a {R}, a frontal close-up of Croco's face, shoulders and both hands from the very first frame, his round face, short rounded snout, rosy cheeks and big sparkly eyes facing the camera, he holds both small hands up beside his cheeks with palms forward and gently shakes them loosely and slowly in a playful wiggle. Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,False,CM+FRONT+HANDS+STILL+"exactly one Croco, no other characters, no objects in his hands, "+COMMON.replace(" no waving.",""),f"in a {R}, a medium frontal full-body shot of Croco standing on the soft round rug facing the camera, he raises both arms up high above his head and gently shakes his hands slowly, then slowly lowers his arms down low near his knees and gently shakes his hands there. Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+FRONT+HANDS+STILL+"exactly one Croco, no other characters, no objects in his hands, "+COMMON,f"in a {R}, a medium frontal shot of Croco standing on the soft round rug facing the camera, he stops moving and stands very still with his arms resting softly at his sides, his orange dungaree overalls exactly as described with the yellow star on the front pocket, then he slowly clasps his hands together in front of him and smiles proudly, gentle and calm. Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[None if s is None else build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
