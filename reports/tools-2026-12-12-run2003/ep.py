import json,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ep_base import *
CM="Croco keeps his mouth softly closed in a gentle smile for the whole clip, lips together, no open mouth, no laughing, no tongue, no talking, no lower teeth, both eyes stay wide open and sparkly, no winking, no sleepy or half-closed eyes, "
WALK="slow calm walking only, no jumping, no running, no falling, no climbing, no spinning, "
STILL="slow gentle in-place motion only, no jumping, no running, no falling, no climbing, no spinning, "
HANDS="exactly one Croco, exactly two arms and two hands, no food, no eating, no drum, no tummy ache, no sad face, no hands covering the pocket star, "
ARCH="no steps, no stairs, no door, no gate that closes, no tall arch, "
ARCHP=" The flower arch is small, low and wide, covered with soft pink and white flowers, on flat ground."
PB="Pebble never goes inside the shell, no tan or beige shell, no clothing on Pebble, no angry faces, no pushing, no crying, "
PBP=" Pebble is much smaller than Croco and walks slowly on four short stubby legs."
G="sunny pastel garden with soft green grass and round flower bushes"
EP={}
EP["20261213-01"]=[
 (4,False,CM+HANDS+STILL+COMMON,f"in a {G}, a frontal close-up of Croco's face and upper body from the very first frame, his round face, short rounded snout, rosy cheeks and big sparkly eyes facing the camera, Croco looks down curiously at his round tummy and slowly places both short hands on his tummy, then looks back up at the camera, Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,False,CM+HANDS+STILL+COMMON,f"in a {G}, a full-body frontal shot: Croco stands on the grass facing the camera and gently pats his round tummy with both short hands, pat, pat, pat, slowly and softly, his feet stay in place, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+HANDS+STILL+COMMON,f"in a {G}, a medium frontal shot of Croco from the knees up facing the camera: Croco slowly rubs his round tummy in gentle circles with one short hand, round and round, then rests both hands still on his tummy and looks happy and calm, Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
EP["20261213-02"]=[
 (4,False,CM+ARCH+STILL+"exactly one Croco, no other characters, "+COMMON,f"in a {G}, a frontal close-up of Croco's face and shoulders from the very first frame, his round face, short rounded snout, rosy cheeks and big sparkly eyes facing the camera, behind him a small low round flower arch over the garden path, Croco slowly turns his head to look to the side as if someone is coming, then looks back at the camera."+ARCHP+" Croco has a sweet smile, vertical 9:16, calm steady close-up, slow gentle motion."),
 (4,True,CM+ARCH+PB+WALK+"exactly one Croco and one Pebble, "+COMMON,f"in a {G}, a medium wide frontal shot: the small low round flower arch stands in the middle of the flat garden path, Croco stands beside the arch on the left side, he steps aside and gently holds out one open hand toward the arch, inviting, while small Pebble slowly walks on the path through the flower arch toward the camera."+ARCHP+PBP+" Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion."),
 (4,False,CM+ARCH+WALK+"exactly one Croco, no other characters, "+COMMON,f"in a {G}, a full-body frontal shot: Croco slowly walks along the flat garden path through the small low round flower arch toward the camera with small calm steps, soft petals stay on the flowers."+ARCHP+" Croco has a sweet smile, vertical 9:16, steady frontal shot, slow gentle motion.")]
FRONT="no side view, no profile view of Croco, Croco never turns sideways, "
EP["20261213-02r"]=[None,(4,True,FRONT+CM+ARCH+PB+WALK+"exactly one Croco and one Pebble, "+COMMON,f"in a {G}, a medium wide frontal shot: the small low round flower arch stands in the middle of the flat garden path, Croco stands on the grass on the left side of the arch with his body and face turned toward the camera the whole time, he gently holds out one open hand toward the arch, inviting, while small Pebble slowly walks on the path through the flower arch toward the camera."+ARCHP+PBP+" Croco has a sweet smile with his mouth softly closed, vertical 9:16, steady frontal shot, slow gentle motion."),None]
EP["20261213-01r"]=[None,None,(4,False,"no pointed teeth, no triangular teeth, no side teeth, "+CM+HANDS+STILL+COMMON,f"in a {G}, a medium frontal shot of Croco from the knees up facing the camera: Croco slowly rubs his round tummy in gentle circles with one short hand, round and round, then rests both hands still on his tummy and looks happy and calm, Croco has a sweet smile with his mouth softly closed and two tiny rounded ivory baby teeth just peeking out, vertical 9:16, steady frontal shot, slow gentle motion.")]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[None if s is None else build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
