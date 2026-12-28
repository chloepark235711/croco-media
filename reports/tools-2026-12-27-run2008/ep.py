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
BODY="exactly two arms and two legs, no metal buckles, no clasps, plain orange straps with one round wooden button on each side, "
CALM="like a calm happy little statue, lips softly together, looking at the camera with happy sparkly eyes and only breathing softly"
ONE1="exactly one Croco, no other characters, no face on the pumpkin or feather, no carved pumpkin, no jack-o-lantern, "
T=" no tapered teeth, no long teeth, no fangs,"
PUMP="big round smooth plain orange pumpkin with a short green stem"
FEA="big soft fluffy plain white feather"
EP["20261228-01"]=[
 (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly one pumpkin, no feather, the pumpkin stays on the rug, no lifting,",f"in a {R}, a frontal close shot of Croco's face and upper body from the very first frame, {F}, he sits on the rug and right in front of him at the bottom of the frame rests one {PUMP}, both his hands already rest on top of the pumpkin, Croco sits {CALM}, the two wooden buttons and the yellow star on his front pocket stay visible above the pumpkin."+E),
 (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly one feather, no pumpkin, no bird, the feather does not touch his face, the feather stays in his hand,",f"in a {R}, a medium frontal shot from a little farther away with his whole body inside the frame: Croco sits on the soft round rug facing the camera, {F}, from the very first frame he holds one small soft fluffy plain white feather upright in one hand low beside his body, below his cheek and well away from his face, the whole feather inside the frame, the other hand rests in his lap, Croco holds this pose {CALM}, the two wooden buttons and the yellow star on his front pocket stay clearly visible."+E),
 (4,False,CM+FRONT+ONE1+STILL+BODY+COMMON+T+" exactly one pumpkin and exactly one feather, nothing moves by itself, nothing floats, no zoom, no cut, no camera change, no cropped pumpkin, no cropped feather,",f"in a {R}, one single continuous locked camera shot, a medium frontal shot from slightly above: Croco sits on the rug in the middle facing the camera, {F}, on the rug directly in front of his feet in the lower part of the frame two objects lie side by side with a clear gap, both small, whole and fully inside the frame away from the edges: on the left one small round smooth plain orange pumpkin with a short green stem, on the right one small soft fluffy plain white feather lying flat on the rug, Croco rests {CALM}, his hands in his lap, the two wooden buttons and the yellow star on his front pocket stay clearly visible above them."+E)]
BOOK="plain soft pastel-blue picture book"
NOTEXT="no writing, no letters, no numbers, no words on the book, only one simple big yellow flower picture, the pages do not turn, no other books, "
TWO="no fourth spot on the shell, no extra spots, no spots on Pebble's head or body, Pebble stays in the shell the normal way, no zoom, exactly one Croco and exactly one Pebble, no other characters, Pebble has exactly three sky-blue spots on the lavender shell, Pebble has no clothing and no teeth, Pebble keeps the mouth closed, Pebble never goes inside the shell, no cropped heads, "
EP["20261228-02"]=[
 (4,False,CM+FRONT+"exactly one Croco, no other characters, "+NOTEXT+STILL+BODY+COMMON+T+" the book stays closed,",f"in a {R}, a frontal close shot of Croco's face and upper body from the very first frame, {F}, he sits on the rug and holds one small closed {BOOK} low on his lap with both hands, its cover shows only one simple big yellow flower, Croco stays {CALM}, the two wooden buttons and the yellow star on his front pocket stay visible above the book."+E),
 (4,True,CM+FRONT+TWO+NOTEXT+STILL+BODY+COMMON+T,f"in a {R}, one continuous locked wide frontal shot from a little farther away with both characters small in the center and clear empty space on the left and right edges, whole heads and whole bodies fully inside the frame: Croco and small round Pebble sit close side by side on the rug, both facing the camera, Croco on the left, {F}, Pebble on the right, a little smaller than Croco, sitting upright and facing straight to the camera so the smooth plain lavender shell shows only as a rim behind the back, with exactly three round sky-blue spots, on the rug in front of them lies one open {BOOK} with one simple big yellow flower picture on its plain cream pages, both rest like two calm happy little statues, lips softly together, only breathing softly, the two wooden buttons and the yellow star on Croco's front pocket stay clearly visible."+E),
 (4,False,CM+FRONT+"exactly one Croco, no other characters, "+NOTEXT+STILL+BODY+COMMON+T,f"in a {R}, a medium frontal shot from slightly above: Croco sits on the rug facing the camera, {F}, on the rug in front of his feet lies one open {BOOK} fully inside the frame with one simple big yellow flower picture on its plain cream pages, Croco points one hand gently down toward the flower picture and stays {CALM}, the two wooden buttons and the yellow star on his front pocket stay clearly visible."+E)]
if __name__=="__main__":
    if sys.argv[1]=="plan": print(json.dumps({e:[build(s[3],s[1],s[2]) for s in EP[e]] for e in EP},indent=1))
    else:
        d,pb,x,s=EP[sys.argv[1]][int(sys.argv[2])-1]
        print(json.dumps({"prompt":build(s,pb,x),"image_urls":sys.argv[3:],"duration":d,"resolution":"720p","aspect_ratio":"9:16"}))
