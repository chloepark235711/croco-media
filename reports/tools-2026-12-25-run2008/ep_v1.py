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
ONE1="exactly one Croco, no other characters, no faces on the balls or baskets, "
BODY="exactly two arms and two legs, no metal buckles, no clasps, plain orange straps with one round wooden button on each side, "
BASK="plain round low woven pastel-cream basket with no handle, no lid and no ribbon"
OBJ="baskets stay the same size and shape, balls never move by themselves, no throwing, no bouncing, no toys with faces, "
EP["20261226-01"]=[
 (4,False,CM+FRONT+ONE1+OBJ+STILL+BODY+COMMON,f"in a {R}, a frontal close shot of Croco's face and upper body from the very first frame, {F}, he sits on the rug and right in front of him at the bottom of the frame stands one {BASK}, filled to the top with many plain soft pastel balls in pink, yellow and blue, Croco looks at the camera with happy curious eyes and slowly rests one hand on the rim of the full basket, the wooden buttons and the yellow star on his front pocket stay visible above the basket."+E),
 (4,False,CM+FRONT+ONE1+OBJ+STILL+BODY+COMMON+" no balls anywhere, nothing inside the basket, no cushions inside the basket,",f"in a {R}, a medium frontal shot from slightly above: Croco sits on the rug facing the camera, {F}, right in front of his feet stands one single {BASK}, completely empty, its open top faces the camera so the bare woven bottom inside is clearly visible with nothing in it, Croco slowly points one hand down at the empty basket and gently tilts his head, the wooden buttons and the yellow star on his front pocket stay clearly visible."+E),
 (4,False,CM+FRONT+ONE1+OBJ+STILL+BODY+COMMON+" exactly two baskets, no balls in the right basket, no loose balls on the rug,",f"in a {R}, a medium frontal shot from slightly above: Croco sits on the rug in the middle facing the camera, {F}, on the left side of the frame stands one {BASK} filled to the top with many plain soft pastel balls in pink, yellow and blue, on the right side of the frame stands a second identical basket that is completely empty with its bare woven inside clearly visible, Croco's hands rest in his lap and he sways very slowly side to side in place, the wooden buttons and the yellow star on his front pocket stay clearly visible."+E)]
G="pastel garden with soft green grass and round flower bushes on a bright calm day with soft light clouds and a very light gentle drizzle of a few small soft raindrops"
UMB="one large plain soft-yellow umbrella with a simple rounded wooden handle"
RAIN="no thunder, no lightning, no storm, no strong wind, no puddles, no flooding, no dark sky, no pond, no raincoat, no boots, the umbrella never covers any face, no sharp umbrella tip, exactly one umbrella, no pattern on the umbrella, "
EP["20261226-02"]=[
 (4,False,CM+FRONT+"exactly one Croco, no other characters, "+RAIN+STILL+BODY+COMMON,f"in a {G}, a frontal close shot of Croco's face and upper body from the very first frame, {F}, he holds {UMB} upright above his head with one hand, the umbrella is open behind and above his head, a few small soft raindrops fall gently around the umbrella, Croco looks at the camera with happy curious eyes and slowly lifts his other hand, palm up, beside his cheek to feel the drizzle, the wooden buttons and the yellow star on his front pocket stay visible."+E),
 (4,False,CM+FRONT+"exactly one Croco, no other characters, "+RAIN+STILL+BODY+COMMON,f"in a {G}, a medium frontal shot: Croco stands on the grass on the left side of the frame facing the camera, {F}, he holds {UMB} upright with one hand, and slowly moves the umbrella a little toward the empty space beside him on the right to make room for a friend, his other hand makes a small slow inviting gesture, the wooden buttons and the yellow star on his front pocket stay clearly visible."+E),
 (4,True,CM.replace("Croco keeps","Croco and Pebble like two happy little statues, lips softly together, Croco keeps")+FRONT+"exactly one Croco and one Pebble, Pebble's shell is lavender with exactly three sky-blue spots, no spots on Pebble's head or body, Pebble stays in the shell the normal way, "+RAIN+STILL+BODY+COMMON,f"in a {G}, a medium frontal shot: Croco and Pebble stand close side by side on the grass under {UMB}, both facing the camera, both dry and cozy, Croco on the left, {F}, holding the umbrella handle with one hand, small round Pebble on the right, a little smaller than Croco, lips softly together, a few small soft raindrops fall gently outside the umbrella, both stay calm and only breathe softly, the wooden buttons and the yellow star on Croco's front pocket stay clearly visible."+E)]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
