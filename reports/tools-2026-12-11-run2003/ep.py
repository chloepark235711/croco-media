import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep_base import *
CM="Croco keeps his mouth softly closed in a gentle smile for the whole clip, lips together, no open mouth, no laughing, no tongue, no talking, no lower teeth, both eyes stay wide open and sparkly, no winking, no sleepy or half-closed eyes, "
FROG="The frog is one small round chubby bright-green baby frog with a pale-yellow tummy, big round friendly black eyes with white highlights, a tiny closed smile, soft smooth toy-like skin, not resembling any franchise frog, it sits calmly on a flat smooth gray garden stone in the grass and only gently puffs its round throat, no hopping, no jumping, no tongue, exactly one Croco and one frog, no pond, no water, no puddle, "
STILL="slow gentle in-place motion only, no jumping, no running, no falling, no climbing, no spinning, "
LEAF="a few big soft green and yellow leaves drift down very slowly in a gentle breeze, no flashing, no sparkles, the light stays soft and steady, "
GS="sunny pastel garden with soft green grass, round flower bushes and a flat smooth gray garden stone"
GW="sunny pastel garden on a gentle breezy day with soft green grass, round flower bushes and a small leafy tree whose leaves sway softly"
EP={}
EP["20261212-01"]=[
 (4,False,CM+FROG+STILL+COMMON,f"in a {GS}, a frontal close-up of Croco's face and shoulders from the very first frame, his round face, short rounded snout and big sparkly eyes facing the camera, a small round bright-green baby frog sits on the flat garden stone just beside his shoulder, Croco slowly lifts one hand to his ear in a gentle listening gesture and looks curiously toward the frog, Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,False,CM+FROG+STILL+COMMON,f"in a {GS}, a medium shot: Croco stands on the grass on the left side facing the camera, and on the right side one small round bright-green baby frog sits on the flat smooth gray stone, the frog gently puffs its round throat in and out, Croco looks at the frog and points softly toward it with one hand, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+FROG+STILL+COMMON,f"in a {GS}, Croco crouches gently on the grass beside the flat stone facing the camera, full upper body visible, the small round bright-green baby frog sits on the stone next to him, both look happy, Croco sways very slowly side to side in place and the frog gently puffs its throat, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
EP["20261212-02"]=[
 (4,False,CM+LEAF+STILL+"exactly one Croco, "+COMMON,f"in a {GW}, a frontal close-up of Croco's face and shoulders from the very first frame, his round face, short rounded snout and rosy cheeks facing the camera, one big soft green leaf drifts slowly past his face in the gentle breeze, Croco watches it and slowly tilts his head to one side, Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,False,CM+LEAF+STILL+"exactly one Croco, exactly two arms, "+COMMON,f"in a {GW}, a full-body frontal shot: Croco stands on the grass facing the camera with both short arms raised softly above his head, and he sways his whole body very slowly to the left and then very slowly to the right like a gentle tree in the breeze, his feet stay in place, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+LEAF+STILL+"exactly one Croco, exactly two arms, "+COMMON,f"in a {GW}, a full-body frontal shot: Croco stands on the grass facing the camera, he slowly lowers both short arms to his sides and then stands very still and calm like a statue, the breeze becomes calm and one leaf settles softly on the grass, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
FR2="the frog stays a tiny bright-green frog the whole clip, much smaller than Croco, about the size of Croco's hand, with frog legs folded and no snout, no rosy cheeks, it never changes into another animal, no second crocodile, no second character like Croco, "
EP["20261212-01r"]=[None,None,(4,False,FR2+CM+FROG+STILL+COMMON,f"in a {GS}, Croco stands on the grass on the left beside the flat stone facing the camera, full upper body visible, a tiny bright-green baby frog much smaller than Croco sits on the flat stone on the right at the height of Croco's tummy, both look happy, Croco sways very slowly side to side in place and the tiny frog gently puffs its throat, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[None if s is None else build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
