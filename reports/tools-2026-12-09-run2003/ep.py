import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep_base import *
CM="Croco keeps his mouth fully closed in a soft gentle smile for the whole clip, lips together, no open mouth, no laughing, no tongue, no talking, no lower teeth, both eyes stay wide open and sparkly, no winking, no sleepy or half-closed eyes, "
TB="The teddy bear is a plain small soft light-brown toy with two small dot eyes, no clothing, no bow, no ribbon, not resembling any franchise bear, the teddy lies still and never moves by itself, "
FEET="slow careful steps in place only, no jumping, no running, no falling, no slipping, no spinning, exactly one Croco, "
EP={}
EP["20261210-02"]=[
 (4,False,CM+TB+FEET+COMMON,f"in a {R}, a frontal close-up of Croco's face and shoulders from the very first frame, his round face, short rounded snout and big sparkly eyes facing the camera, behind him on a soft pastel cushion a small plain light-brown teddy bear lies asleep under a tiny pastel blanket, Croco slowly raises one finger to his closed smiling lips in a gentle quiet 'shh' gesture, Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,False,CM+TB+FEET+COMMON,f"in the {R}, Croco faces the camera from the front the whole time, full body visible from head to feet, he tiptoes slowly and quietly in place on the soft round rug, lifting his heels and stepping softly on his toes, his short arms held out gently to the sides for balance, a small teddy bear asleep on a cushion in the soft background, Croco has a sweet smile, vertical 9:16, steady frontal full-body shot, slow gentle motion."),
 (4,False,CM+FEET+COMMON,f"in a {G}, Croco faces the camera from the front the whole time, full body visible from head to feet, he does slow happy gentle stomps in place on the soft green grass, lifting one chunky foot and putting it down, then the other foot, his short arms swinging a little, Croco has a sweet smile, vertical 9:16, steady frontal full-body shot, slow gentle motion.")]
NF="absolutely nothing on Croco's face or snout, no ball, no red ball, no round object on his nose, no clown nose, no props in his hands, no toys near his face, "
EP["20261210-02r"]=[None,(4,False,NF+CM+TB+FEET+COMMON,f"in the {R}, Croco faces the camera from the front the whole time, full body visible from head to feet, his face clear and uncovered, he walks slowly and quietly in place on tiptoe on the soft round rug, his heels lifted high and only his toes touching the rug, stepping softly and carefully, his short arms held out gently to the sides for balance, a small plain teddy bear asleep on a cushion far in the soft background, Croco has a sweet smile, vertical 9:16, steady frontal full-body shot, slow gentle motion."),None]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[None if s is None else build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
